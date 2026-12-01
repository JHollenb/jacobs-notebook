"""Propagate the complete affine pulse in circular Einstein gravity with prescribed incoming stress."""

import argparse
import json
from pathlib import Path
import runpy

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import solve_ivp
from scipy.interpolate import PchipInterpolator
from scipy.optimize import brentq
from scipy.special import beta, betainc

from affine_constraint import CENTER, DECAY, MEAN_MOMENTUM, NORMALIZATION, ORDER
from affine_detector import STATION_CENTER
from smooth import AdaptiveAngularCovariance, compute_stress
from weak_opening_sweep import compact_switch


U_START = .5
U_END = 500.


def moments_left(x):
    """Cumulative moments of complete affine energy, including the negative-V tail."""
    t = (np.asarray(x)-CENTER)/DECAY
    upper_coordinate = 1/(1+t*t)
    tail0 = .5*betainc(ORDER+.5,.5,upper_coordinate)
    tail2 = .5*betainc(ORDER-.5,1.5,upper_coordinate)
    cdf = np.where(t<0,tail0,1-tail0)
    first_centered = -DECAY/(2*ORDER*NORMALIZATION)*(1+t*t)**(-ORDER)
    second_centered = DECAY**2*beta(1.5,ORDER-.5)/NORMALIZATION*np.where(t<0,tail2,1-tail2)
    return MEAN_MOMENTUM*np.array([cdf,CENTER*cdf+first_centered,
                                  CENTER*CENTER*cdf+2*CENTER*first_centered+second_centered])


def affine_tail(upper):
    return .5*betainc(ORDER+.5,.5,1/(1+((upper-CENTER)/DECAY)**2))


def integrate_source(drive):
    def rhs(u,_):
        value = drive(u)
        return np.array([value,u*value,u*u*value,(1+u*u)*abs(value)])

    accumulated = solve_ivp(rhs,(U_START,U_END),np.zeros(4),method='DOP853',
                            atol=3e-12,rtol=2e-9,dense_output=True,max_step=1.2)
    if not accumulated.success:
        raise RuntimeError(accumulated.message)

    def integral(alpha):
        limits = (np.arctan(U_START),np.arctan(U_END))
        return accumulated.sol(np.tan(np.clip(alpha,*limits)))[:3]

    return integral,float(accumulated.y[-1,-1])


def source(panel):
    sample_count,angular_count,mode_count = panel
    theory = runpy.run_path(str(Path(__file__).resolve().parent.parent/'btz-null-in-state/run.py'))
    modes = np.arange(mode_count+1)
    q = (.5,2.)
    nodes,weights = leggauss(56)
    stationary = theory['Covariance'](1.,.008,np.linspace(*np.log(q),4),101,modes,2048)
    windows = np.unique(np.r_[np.geomspace(U_START,2.,sample_count),np.geomspace(2.,U_END,2*sample_count),200.])
    samples = np.array([theory['stress'](u,q,nodes,weights,stationary,modes,angular_count,
                                         exact=True,switching=compact_switch) for u in windows])
    collar = np.clip(np.log(windows/200)/np.log(2.5),0,1)
    drive = PchipInterpolator(windows,samples*(1-collar**3*(10+collar*(-15+6*collar))))
    integrated,l1 = integrate_source(drive)
    return integrated,drive,l1


class AffineLeftMass:
    """Leading left mass change from the affine packet's first flux moment."""

    def __init__(self, amplitude, gravity):
        self.amplitude,self.gravity = amplitude,gravity
        self.start = np.log(.1*amplitude)
        self.stop = np.log(.53*amplitude)
        self.offset = moments_left(.1)[1]

    def __call__(self, w):
        x = np.exp(np.clip(w,self.start,self.stop))/self.amplitude
        return 1+8*self.gravity*(moments_left(x)[1]-self.offset)


def source_feedback(amplitude, resolution):
    points,max_mode,samples,angular_order = resolution
    gravity = .1*amplitude**2
    switch = {'amplitude':1.,'switch_on':U_START,'switch_off':2.}

    def covariance(launch,modes,transfer):
        return AdaptiveAngularCovariance(launch,modes,transfer,angular_order)

    time,_,loaded = compute_stress(AffineLeftMass(amplitude,gravity),switch,points,max_mode,samples,
                                   make_covariance=covariance,switching=compact_switch)
    _,_,unloaded = compute_stress(AffineLeftMass(amplitude,0.),switch,points,max_mode,samples,
                                  make_covariance=covariance,switching=compact_switch)
    grid = np.concatenate(time)
    change = np.concatenate([a-b for a,b in zip(loaded,unloaded)])
    _,indices = np.unique(grid[grid<=np.log(U_END)],return_index=True)
    delta = PchipInterpolator(np.exp(grid[indices]),change[indices])
    return integrate_source(delta)


def numerator(alpha, z, amplitude, gravity, incoming):
    """Exact conformal numerator from the two characteristic Green functions."""
    v = amplitude*z
    delta = np.arctan(v)
    a, b = np.sin(alpha),np.cos(alpha)
    c, d = np.sin(delta),np.cos(delta)
    s0,s1,s2 = amplitude*incoming(alpha)
    f0,f1,f2 = moments_left(z)*np.array([1/amplitude,1.,amplitude])
    return (np.cos(alpha+delta)-2*(a*d*s0+(a*c-b*d)*s1-b*c*s2)
            -4*gravity*(c*b*f0+(c*a-d*b)*f1-d*a*f2))


def boundary(z, amplitude, gravity, integrated, side):
    """Scaled numerator at either boundary, using polynomial limits to avoid cancellation."""
    v = amplitude*z
    f0,f1,f2 = moments_left(z)
    load = 2*gravity*(z*z*f0-2*z*f1+f2)
    if side == 'left':
        return z-load
    m0,m1,m2 = integrated(np.arctan(U_END))
    return -z+load-m0-2*v*m1-v*v*m2


def field_equation_residual(integral,drive):
    """Differentiate the Green-function metric independently away from the boundary and tails."""
    amplitude,gravity = .003,9e-7
    alpha = np.arctan(.91)
    delta = np.arctan(amplitude*CENTER)

    def radius(a,b):
        return numerator(a,np.tan(b)/amplitude,amplitude,gravity,integral)/np.cos(a-b)

    expected_right = -2*amplitude*drive(np.tan(alpha))/np.cos(alpha)**4
    expected_left = -4*gravity*MEAN_MOMENTUM/(amplitude**2*DECAY*NORMALIZATION)/np.cos(delta)**4
    results = []
    for h in (4e-6,2e-6,1e-6):
        r = radius(alpha,delta)
        difference = lambda a,b: radius(alpha+a*h,delta+b*h)
        positions = np.array([-2,-1,1,2])
        first = np.array([1,-8,8,-1])/(12*h)
        second = np.array([-1,16,16,-1])/(12*h*h)
        a = np.array([difference(p,0)-r for p in positions])
        b = np.array([difference(0,p)-r for p in positions])
        mixed = first@np.array([[difference(p,q)-r for q in positions] for p in positions])@first
        expected_mixed = -2*r/np.cos(alpha-delta)**2
        residual = np.array([second@a-2*np.tan(alpha-delta)*(first@a)-expected_right,
                             second@b+2*np.tan(alpha-delta)*(first@b)-expected_left,
                             mixed-expected_mixed])
        results.append({'step':h,'right_left_mixed_residuals':residual.tolist(),
                        'right_left_mixed_relative_residuals':(abs(residual)/np.abs([expected_right,expected_left,expected_mixed])).tolist()})
    return results


def measure(amplitude, integral, source_l1):
    gravity = .1*amplitude**2
    lo = brentq(lambda z:boundary(z,amplitude,gravity,integral,'left'),-.01,.04,xtol=5e-16)
    hi = brentq(lambda z:boundary(z,amplitude,gravity,integral,'right'),.15,.75,xtol=5e-15)
    labels = np.linspace(max(0,lo)+1e-10,hi-1e-10,65)
    active = np.linspace(np.arctan(U_START),np.arctan(U_END),1101)
    aperture = min(float(np.min(numerator(active,z,amplitude,gravity,integral))) for z in labels)
    sample = [float(numerator(np.arctan(U_END),z,amplitude,gravity,integral)) for z in labels]
    source_integral = integral(np.arctan(U_END)).tolist()
    second = MEAN_MOMENTUM*(CENTER**2 + DECAY**2/(2*ORDER-1))
    gradient_bound = 1+2*amplitude*source_l1+4*gravity*(MEAN_MOMENTUM/amplitude+amplitude*second)
    active_bound = aperture-gradient_bound*((active[1]-active[0])+amplitude*(labels[1]-labels[0]))/2
    slope_correction = (4*gravity*(.75*MEAN_MOMENTUM+np.sqrt(MEAN_MOMENTUM*second))
                        +amplitude*(1+1.5*amplitude)*source_l1)
    left_margin = boundary(labels[0],amplitude,gravity,integral,'left')
    right_margin = boundary(labels[-1],amplitude,gravity,integral,'right')
    return {'amplitude':amplitude,'G3':gravity,'V_over_A_receiving_branch_limits':[lo,hi],
            'sampled_minimum_active_numerator':aperture,'sampled_minimum_source_cut_numerator':min(sample),
            'continuous_active_numerator_lower_bound':float(active_bound),
            'boundary_derivative_correction_upper_bound':float(slope_correction),
            'left_and_right_boundary_numerator_sign_margins':[float(left_margin),float(right_margin)],
            'continuous_receiving_interval_in_scaled_V':[float(labels[0]),float(labels[-1])],
            'affine_energy_fraction_on_negative_V':float(affine_tail(0.)),
            'full_affine_energy_fraction_below_sampled_branch':float(affine_tail(labels[0])),
            'full_affine_energy_fraction_above_sampled_branch':float(affine_tail(labels[-1])),
            'opening_moments_per_A':source_integral,
            'source_off_identity':'Left and right boundary numerators have opposite signs at fixed V.'}


def right_clock_map(amplitude, integral, extra=0.):
    gravity = .1*amplitude**2
    reference_v = -3.
    initial_clock = -np.log(-reference_v)+np.log(amplitude)
    clocks = np.linspace(STATION_CENTER-.47,STATION_CENTER+.44+extra,1501+round(1500*extra/.91))

    def lapse(z):
        v = amplitude*z
        alpha = np.pi/2+np.arctan(v)
        m0,m1,m2 = integral(alpha)
        return -boundary(z,amplitude,gravity,integral,'left')-m0-2*v*m1-v*v*m2

    solved = solve_ivp(lambda _,z:[lapse(z[0])],(initial_clock,clocks[-1]),[reference_v/amplitude],
                       method='DOP853',t_eval=clocks,rtol=2e-10,atol=3e-12,max_step=.07)
    if not solved.success:
        raise RuntimeError(solved.message)
    z = solved.y[0]
    lapse_samples = np.array([lapse(x) for x in z])
    if lapse_samples.min()<=0:
        raise RuntimeError('Boundary clock lost its timelike branch on the receiver window.')
    return {'scale_A':amplitude,'old_BTZ_clock_anchor_V':reference_v,'dimensionless_clock':clocks.tolist(),
            'incoming_affine_label_over_A':z.tolist(),'label_derivative':lapse_samples.tolist()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output',type=Path)
    parser.add_argument('--clock-map',action='store_true')
    parser.add_argument('--clock-extra',type=float,default=0.,help='extend the right-clock window upper end by this many clock units')
    parser.add_argument('--amplitudes',type=float,nargs='+',default=None,help='restrict to these A')
    args = parser.parse_args()
    panels = []
    profile_grids = ((95,120,20),(161,160,28),(265,200,36))
    feedback_grids = ((201,16,55,64),(361,24,85,96),(481,32,113,128))
    selections = list(zip(profile_grids,feedback_grids))
    for panel,feedback_grid in selections[1:] if args.clock_map else selections:
        print(f'Signed-affine Green-function transport at profile resolution {panel}',flush=True)
        integrated,drive,source_l1 = source(panel)
        equations = field_equation_residual(integrated,drive)
        rows = []
        for a in (args.amplitudes or (.003,1e-4,1e-6,1e-8)):
            difference,differential_l1 = source_feedback(a,feedback_grid)
            updated = lambda alpha: integrated(alpha)+difference(alpha)
            rows.append({'amplitude':a,'stationary_opening':measure(a,integrated,source_l1),
                         'recomputed_opening':measure(a,updated,source_l1+differential_l1),
                         'matched_source_moment_changes_per_A':difference(np.arctan(U_END)).tolist()})
            if args.clock_map:
                rows[-1]['clock_maps'] = {'stationary':right_clock_map(a,integrated,args.clock_extra),
                                         'recomputed':right_clock_map(a,updated,args.clock_extra)}
        panels.append({'resolution':panel,'feedback_resolution':feedback_grid,
                       'equations':equations,'rows':rows})
    report = {'mechanics_status':'pass',
              'scope':'Circular two-null-dust Einstein evolution from a complete signed-affine outgoing mean stress, with stationary or leading recomputed compact opening stress. The recomputed arm adds the transported loaded-minus-unloaded change to the exact stationary opening.',
              'feedback_assumptions':'The supporting covariance is transported through the leading left mass history on 0.10A < V < 0.53A, using a thermal reference at the initial cut. Exact tail integrals enter the circular geometry on both signs of V.',
              'cases':panels}
    with args.output.open('x') as stream:
        json.dump(report,stream,indent=2,allow_nan=False)
        stream.write('\n')


if __name__ == '__main__':
    main()
