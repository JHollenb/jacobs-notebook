"""Scale the opening, packet, Newton coupling, and supporting species together."""

import argparse
import json
from pathlib import Path
import runpy

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import simpson

from quantum_payload import OneQuantumStream, make_modes, run_stream
from quantum_payload_feedback import integrated_source
import smooth


def settings_for(amplitude, gravity, p_v, energy):
    rows=[]
    for label, target_species_scale in (('balanced',np.sqrt(np.pi*amplitude/2)),('ultraviolet_scaled',amplitude**.75)):
        count=max(1,round(target_species_scale/gravity))
        species=count*gravity
        g=np.pi*amplitude/(2*species)
        rows.append({'schedule':label,'supporting_species':count,'single_species_coupling':g,
                     'species_cutoff_length_lower_scale_in_AdS_units':species,
                     'boosted_signal_gravity_scale':gravity*p_v,
                     'species_cutoff_times_individual_CM_energy_proxy':species*np.sqrt(p_v),
                     'species_cutoff_times_launch_mean_energy':species*energy,
                     'independent_species_smeared_noise_prefactor':gravity*np.sqrt(count)/amplitude})
    return rows


def compact_switch(q):
    x = np.log(q)/np.log(2.)
    inside = abs(x)<1.
    profile = np.zeros_like(x)
    profile[inside] = np.exp(1-1/(1-x[inside]**2))
    return profile


def panel(mesh, amplitudes, angular_order, switching):
    frequency_points, angular_modes, samples = mesh
    old_w, raw_power, power, _, (_, energy, _) = make_modes(905,257)
    theory=runpy.run_path(str(smooth.ROOT/'btz-null-in-state/run.py'))
    modes=np.arange(angular_modes+1)
    nodes,weights=leggauss(48)
    # The unloaded covariance formula uses no transported slice data.
    stationary=theory['Covariance'](1.,.008,np.linspace(np.log(.5),np.log(2.),4),101,modes,2048)
    rows=[]
    for amplitude in amplitudes:
        # Keep the ratio of the packet's far-edge V to the source amplitude fixed.
        w=old_w+np.log(.28*amplitude)-old_w[-1]
        load=power[:,0,0].real
        gravity=.1*amplitude**2
        p_v=simpson(raw_power[:,0,0].real*np.exp(-w),x=w)
        spec={'switch_on':.5,'switch_off':2.,'amplitude':amplitude}
        print(f'Weak-opening {amplitude:g}, {frequency_points} characteristic nodes',flush=True)
        left=OneQuantumStream(w,load,gravity)
        def covariance(launch, modes, transfer):
            return smooth.AdaptiveAngularCovariance(launch,modes,transfer,angular_order)

        make_covariance=None if angular_order is None else covariance
        time,raw,projected=smooth.compute_stress(left,spec,frequency_points,angular_modes,samples,
                                                make_covariance=make_covariance,switching=switching)
        unloaded_time,unloaded,unloaded_projected=smooth.compute_stress(
            OneQuantumStream(w,load,0.),spec,frequency_points,angular_modes,samples,
            make_covariance=make_covariance,switching=switching)
        for section,unloaded_section in zip(time,unloaded_time):
            np.testing.assert_array_equal(section,unloaded_section)
        stationary_source=[]
        for phase,v in enumerate(time):
            u=np.exp(v)
            u=np.clip(u,.5,2.) if phase==0 else np.maximum(u,np.nextafter(2.,np.inf))
            stationary_source.append(amplitude*np.array([theory['stress'](
                point,(.5,2.),nodes,weights,stationary,modes,4*angular_modes+48,exact=True,
                switching=switching) for point in u]))
        raw_integral=integrated_source(time,raw)
        projected_integral=integrated_source(time,projected)
        exact_integral=integrated_source(time,stationary_source)
        unloaded_integral=integrated_source(time,unloaded)
        # Retain the transported-source result even when its zero-load control fails.
        exact_projected=[]
        for v,s in zip(time,stationary_source):
            x=np.clip((v-np.log(200))/np.log(2.5),0,1)
            exact_projected.append(s*(1-x**3*(10+x*(-15+6*x))))
        differential = [ref + load_source - zero for ref,load_source,zero in
                        zip(exact_projected,projected,unloaded_projected)]
        differential_integral=integrated_source(time,differential)
        differential_l1=sum(simpson(abs(load_source-zero),x=v)
                            for v,load_source,zero in zip(time,projected,unloaded_projected))
        end=max(time[-1][-1]+1.,np.log(500/amplitude))
        time=(time[0],np.r_[time[-1],end])
        projected[-1]=np.r_[projected[-1],0.]
        exact_projected[-1]=np.r_[exact_projected[-1],0.]
        differential[-1]=np.r_[differential[-1],0.]
        mean=run_stream(time,projected,w,load,gravity)
        analytic_opening=run_stream(time,exact_projected,w,load,gravity)
        differential_opening=run_stream(time,differential,w,load,gravity)
        off=run_stream(time,projected,w,load,gravity,drive=0.)
        rows.append({'opening_amplitude':amplitude,'G3_over_AdS_radius':gravity,'packet_V_range':np.exp(w[[0,-1]]).tolist(),
                     'launch_mean_energy':float(energy[0,0].real),'projected_pV':float(p_v),
                     'raw_integrated_opening':raw_integral,'tapered_integrated_opening':projected_integral,
                     'tapered_opening_per_unit_amplitude':projected_integral/amplitude,
                     'exact_stationary_opening_per_unit_amplitude':exact_integral/amplitude,
                     'transported_zero_load_opening_per_unit_amplitude':unloaded_integral/amplitude,
                     'relative_zero_load_source_error':abs((unloaded_integral-exact_integral)/exact_integral),
                     'raw_loaded_minus_unloaded_over_exact_stationary':(raw_integral-unloaded_integral)/exact_integral,
                     'baseline_subtracted_opening_per_unit_amplitude':differential_integral/amplitude,
                     'l1_tapered_differential_source_over_abs_integrated_exact':differential_l1/abs(exact_integral),
                     'mean_reception_with_transported_source':mean,'reception_with_analytic_stationary_source':analytic_opening,
                     'reception_with_baseline_subtracted_source':differential_opening,
                     'source_off_control':off,
                     'species_schedules':settings_for(amplitude,gravity,p_v,energy[0,0].real)})
    return {'mesh':mesh,'angular_quadrature_order_per_interval':angular_order,'rows':rows}


def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('out',type=Path)
    cli.add_argument('--smoke',action='store_true')
    cli.add_argument('--uniform-angles',action='store_true',help='Reproduce the diagnostic with the original uniform FFT.')
    cli.add_argument('--smooth-switch',action='store_true',help='Use a smooth supporting-field switch with the same support and peak.')
    args=cli.parse_args()
    meshes=[(81,7,17)] if args.smoke else [(201,16,55),(361,24,85),(481,32,113)]
    amplitudes=[1e-4,1e-8] if args.smoke else [3e-3,1e-4,1e-6,1e-8]
    orders=[None]*len(meshes) if args.uniform_angles else ([48] if args.smoke else [64,96,128])
    switching=compact_switch if args.smooth_switch else None
    report={'mechanics_status':'pass',
            'scope':'Circular mean-stream model. Each independent supporting species contributes the same linear source response. Species-cutoff and individual center-of-mass scalings are diagnostics, with unit opposing Kruskal momentum in the latter. No explicit many-species noise is simulated.',
            'differential_method':'Apply the matched transported loaded-minus-unloaded change to the exact tapered stationary opening. This exploratory control assumes correlated discretization error and gives no independent verification of the finite-load response.',
            'supporting_switch':'compact_smooth' if switching else 'rectangular',
            'cases':[panel(m,amplitudes,order,switching) for m,order in zip(meshes,orders)]}
    with args.out.open('x') as output:
        json.dump(report,output,indent=2,allow_nan=False)
        output.write('\n')


if __name__=='__main__':
    main()
