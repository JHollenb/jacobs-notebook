"""Check full affine-tail focusing and replay the residual in bases 2, 10, and 109."""

import argparse
from decimal import Decimal, localcontext
import json
from math import floor, log2
from pathlib import Path

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import least_squares
from scipy.special import beta, betainc

from affine_detector import CENTER, DECAY, MEAN_MOMENTUM, ORDER


NORMALIZATION = beta(.5,ORDER+.5)


def flux(x, center=CENTER, width=DECAY):
    t = (x-center)/width
    return MEAN_MOMENTUM/(width*NORMALIZATION)*(1+t*t)**(-ORDER-1)


def analytic(x):
    x = np.asarray(x)
    t = (x-CENTER)/DECAY
    tail = .5*betainc(ORDER+.5,.5,1/(1+t*t))
    cdf = np.where(t<0,tail,1-tail)
    centered_moment = -MEAN_MOMENTUM*DECAY/(2*ORDER*NORMALIZATION)*(1+t*t)**(-ORDER)
    return np.array((-(x-CENTER)*MEAN_MOMENTUM*cdf+centered_moment,-MEAN_MOMENTUM*cdf))


def evolved(x, tolerance):
    """Solve for the radius and slope defects divided by 4G, with incoming tail data."""
    def rhs(t, state):
        return state[1], -flux(t)

    initial = float(x[0]-.4)
    result = solve_ivp(rhs,(initial,float(x[-1])),analytic(initial),method='DOP853',
                       rtol=tolerance,atol=tolerance*.02,max_step=DECAY,t_eval=x)
    if not result.success:
        raise RuntimeError(result.message)
    return result.y


def integrated_constraint(x, center=CENTER, width=DECAY):
    """Independent cell integral of the affine Einstein focusing equation."""
    spacing = x[1]-x[0]
    return -np.array([quad(lambda y:(spacing-abs(y-z))*flux(y,center,width),z-spacing,z+spacing,
                           points=[z],epsabs=1e-15)[0] for z in x[1:-1]])


def blind_recovery(x, nominal):
    def design(center,width):
        return integrated_constraint(x,center,width)

    delta = 1e-6
    nuisances = np.column_stack(((design(CENTER+delta,DECAY)-design(CENTER-delta,DECAY))/(2*delta),
                                 (design(CENTER,DECAY+delta)-design(CENTER,DECAY-delta))/(2*delta)))
    basis,_ = np.linalg.qr(nuisances)
    template = nominal-basis@(basis.T@nominal)
    observations = []
    for offset in (-.002,0.,.002):
        for extra in (0.,.01,.10):
            held = (1+extra)*design(CENTER+offset,DECAY*1.04)
            raw = nominal@held/(nominal@nominal)-1
            projected = template@held/(template@template)-1
            nonlinear = least_squares(lambda p:p[0]*design(CENTER+p[1],DECAY*(1+p[2]))-held,
                                      [1.,0.,0.],xtol=1e-12,ftol=1e-12,gtol=1e-13)
            observations.append({'offset':offset,'width_multiplier':1.04,'true_extra_load':extra,
                                 'raw_extra_load_fit':float(raw),'linear_nuisance_projected_extra_load_fit':float(projected),
                                 'nonlinear_extra_load_fit':float(nonlinear.x[0]-1),
                                 'nonlinear_signed_stencil_residual_l2':float(np.linalg.norm(nonlinear.fun))})
    return {'relative_template_retained_after_projection':float(np.linalg.norm(template)/np.linalg.norm(nominal)),
            'rows':observations}


def fixed_point(positions, radii, stencil, amplitude):
    """Quantize absolute radii and eliminate affine nuisance in the stored integers."""
    panels = []
    with localcontext() as context:
        context.prec = 85
        start = Decimal(str(positions[0]))
        spacing = (Decimal(str(positions[-1]))-start)/(len(positions)-1)
        baseline = [1+Decimal('.012')*(start+i*spacing) for i in range(len(positions))]
        correction = 4*Decimal('.1')*Decimal(str(amplitude))**2
        template = [correction*Decimal(str(y)) for y in stencil]
        norm = sum(t*t for t in template)
        for target in (43,55,67,80,96):
            for radix in (2,10,109):
                digits = floor(target/log2(radix))
                scale = radix**digits
                # A leading subdigit uses leftover bits without changing the lower radix digits.
                leading = (1<<target)//scale
                denominator = scale*leading
                for added in ('0','.01','.10'):
                    requested = Decimal(added)
                    observed = [base+correction*(1+requested)*Decimal(str(y)) for base,y in zip(baseline,radii)]
                    unrounded = [a-2*b+c for a,b,c in zip(observed,observed[1:],observed[2:])]
                    unrounded_estimate = sum(t*d for t,d in zip(template,unrounded))/norm-1
                    encoded = [int((r*denominator).to_integral_value()) for r in observed]
                    diffs = [Decimal(a-2*b+c)/denominator for a,b,c in zip(encoded,encoded[1:],encoded[2:])]
                    recovered = sum(t*d for t,d in zip(template,diffs))/norm-1
                    bound = 2*sum(abs(t) for t in template)/(norm*denominator)
                    panels.append({'opening_amplitude':amplitude,'target_bits':target,'radix':radix,'digits':digits,
                                   'leading_multiplier':leading,'actual_bits':log2(denominator),
                                   'injected_extra_load':float(requested),'recovered_extra_load':float(recovered),
                                   'absolute_error':float(abs(recovered-requested)),
                                   'absolute_prequantization_fit_error':float(abs(unrounded_estimate-requested)),
                                   'absolute_rounding_error_upper_bound':float(bound)})
    return panels


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output',type=Path)
    args = parser.parse_args()
    cases = []
    for cells,tolerance in ((108,1e-8),(216,1e-10),(432,1e-12)):
        positions = np.linspace(.18,.30,cells+1)
        solution = evolved(positions,tolerance)
        stencil = integrated_constraint(positions)
        maximum = float(np.max(abs(np.diff(solution[0],n=2)-stencil)))
        data = {'cells':cells,'ode_tolerance':tolerance,'max_independent_cell_residual':maximum,
                'max_radius_defect_error_in_units_4G':float(np.max(abs(solution[0]-analytic(positions)[0]))),
                'max_slope_defect_error_in_units_4G':float(np.max(abs(solution[1]-analytic(positions)[1])))}
        if cells==108:
            data['coefficient_recovery'] = blind_recovery(positions,stencil)
            data['radix_replay'] = [row for amp in (1e-4,1e-6,1e-8)
                                    for row in fixed_point(positions,solution[0],stencil,amp)]
        cases.append(data)
    total = sum(quad(flux,lo,hi,epsabs=1e-10,epsrel=1e-12)[0] for lo,hi in
                ((-np.inf,CENTER),(CENTER,np.inf)))
    assert abs(total-MEAN_MOMENTUM)<1e-8
    report = {'mechanics_status':'pass','affine_focus_model':'Circular outgoing null flux with r_VV=-4G F_V.',
              'full_flux_integral_times_A':total,
              'full_affine_slope_jump_at_G_point_one_A_squared':[{'opening_amplitude':a,'slope_jump':-.4*a*total}
                                                                for a in (1e-4,1e-6,1e-8)],
              'focus_sign_and_load_recovery':cases}
    with args.output.open('x') as stream:
        json.dump(report,stream,indent=2,allow_nan=False)
        stream.write('\n')


if __name__=='__main__':
    main()
