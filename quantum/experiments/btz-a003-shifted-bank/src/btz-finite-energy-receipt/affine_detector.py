"""Continuum chiral detector and quantum translation with an explicit recoiling opener."""

import argparse
import json
from pathlib import Path
import sys

import numpy as np
from scipy.integrate import quad
from scipy.signal import fftconvolve
from scipy.special import betainc, gammaln, roots_legendre


ORDER = 4
CENTER = .24
MEAN_MOMENTUM = 419.
DECAY = ORDER/MEAN_MOMENTUM
OPENING = .40
STATION_CENTER = -np.log(OPENING-CENTER)
OSCILLATOR_GAP = MEAN_MOMENTUM*(OPENING-CENTER)


def bump(x):
    out = np.zeros_like(x)
    inside = abs(x) < 1
    out[inside] = np.exp(1-1/(1-x[inside]**2))
    return out


def affine_packet(momentum):
    shape = 2*ORDER
    amplitude = (shape*np.log(2*DECAY)-gammaln(shape))/2
    return np.exp(amplitude+(ORDER-.5)*np.log(momentum)-DECAY*momentum+1j*CENTER*momentum)


def local_emitter(momentum, dx, nx):
    """First-order, one-excitation Kraus state from a compact left current source."""
    x = np.linspace(.10,.38,nx)
    collar = .045
    t = np.clip(np.minimum(x-x[0],x[-1]-x)/collar,0.,1.)
    ramp = t**4*(35+t*(-84+t*(70-20*t)))
    source = ramp*(DECAY+1j*(x-CENTER))**-ORDER
    weights = np.ones(nx)
    weights[[0,-1]] = .5
    wave = np.sqrt(momentum)*(np.exp(1j*momentum[:,None]*x)@(weights*source))*(x[1]-x[0])
    wave /= np.sqrt(dx*np.vdot(wave,wave).real)
    reference = affine_packet(momentum)
    return wave, {
        'compact_affine_support': [float(x[0]),float(x[-1])],
        'fidelity_with_analytic_affine_packet':float(abs(np.vdot(reference,wave)*dx)**2),
        'global_mean_affine_momentum_estimate':float(dx*np.sum(momentum*abs(wave)**2)),
        'global_second_affine_moment_estimate':float(dx*np.sum(momentum**2*abs(wave)**2)),
    }


def oscillator(momentum, dp, steps, strength, *, halfwidth=.20, offset=0., gap_factor=1., chirped=False,
               timing_offsets=(0.,), ray_map=None):
    """Pull the physical oscillator's q and p back through exact midpoint kicks."""
    centers = STATION_CENTER+offset+np.asarray(timing_offsets)
    low,high = centers.min()-halfwidth,centers.max()+halfwidth
    times,dt = np.linspace(low,high,steps,endpoint=False,retstep=True)
    times += dt/2
    modes = 2*len(centers)
    detector = np.eye(modes)
    field = np.zeros((modes,len(momentum),2))
    carrier = np.sqrt(dp*momentum/(2*np.pi))
    phases = OSCILLATOR_GAP*gap_factor*(1-np.exp(STATION_CENTER-times) if chirped else times-STATION_CENTER)
    switching = bump((times[:,None]-centers)/halfwidth)
    position = -np.exp(-times)
    slope = -position
    if ray_map is not None:
        from scipy.interpolate import CubicHermiteSpline

        nodes = ray_map['dimensionless_clock']
        if not (nodes[0]<times[0]<times[-1]<nodes[-1]):
            raise RuntimeError('The physical switch extends past the boundary clock map.')
        ray = CubicHermiteSpline(nodes,ray_map['incoming_affine_label_over_A'],ray_map['label_derivative'])
        position,slope = ray(times),ray(times,nu=1)
    for x,speed,weights,phase in zip(position[::-1],slope[::-1],switching[::-1],phases[::-1]):
        # Six compact spatial convolutions with total support .045 times |position|.
        smearing = np.sinc(momentum*.045*speed/(6*np.pi))**6
        theta = x*momentum
        current = speed*(carrier*smearing)[:,None]*np.column_stack((-np.sin(theta),np.cos(theta)))
        q = np.array([np.cos(phase),np.sin(phase)])
        for mode in np.flatnonzero(weights):
            memory = detector[:,2*mode:2*mode+2]
            from_detector = memory@np.array([q[1],-q[0]])
            from_field = field[:,:,0]@current[:,1]-field[:,:,1]@current[:,0]
            kick = strength*weights[mode]*dt
            field += kick*from_detector[:,None,None]*current[None,:,:]
            memory += kick*from_field[:,None]*q[None,:]
    rows = np.column_stack((detector,field.reshape(modes,-1)))
    commutator = rows[:,::2]@rows[:,1::2].T-rows[:,1::2]@rows[:,::2].T
    exact = np.kron(np.eye(len(centers)),[[0,1],[-1,0]])
    np.testing.assert_allclose(commutator,exact,atol=1e-10)
    return field, rows@rows.T/2, float(np.max(abs(commutator-exact)))


def flagged_blocks(x, covariance):
    """One particle across the entire bank, retaining its clock bin and rail."""
    bins = covariance.shape[0]//4
    identity = np.eye(4*bins)
    eta = (1j*identity[::2]-identity[1::2])/np.sqrt(2)
    input_weyl = (1j*np.eye(4)[::2]-np.eye(4)[1::2])/np.sqrt(2)@x.T
    combined = covariance+identity/2
    inverse = np.linalg.inv(combined)
    normalization = 1/np.sqrt(np.linalg.det(combined))
    modes = np.arange(bins)[:,None]+np.array([0,bins])
    outputs = np.zeros((bins,2,2,2,2),dtype=complex)
    vacuum = np.zeros((bins,2,2),dtype=complex)
    for slot,(ra,rb) in enumerate(modes):
        for a,b in np.ndindex(2,2):
            c,d = eta[[ra,rb][a]],eta[[ra,rb][b]].conj()
            vacant = (a==b)-c@inverse@d
            vacuum[slot,a,b] = normalization*vacant
            for i,j in np.ndindex(2,2):
                e,f = input_weyl[j],input_weyl[i].conj()
                outputs[slot,i,j,a,b] = normalization*(vacant*((i==j)-e@inverse@f)
                    +(c@inverse@e)*(d@inverse@f)+(c@inverse@f)*(d@inverse@e))
    return outputs,vacuum


def flagged_information(choi):
    def entropy(values):
        positive = values[values>0]
        return -sum(positive*np.log2(positive))

    reshaped = choi.reshape(len(choi),2,2,2,2)
    failure = np.eye(2)/2 - np.trace(reshaped,axis1=2,axis2=4).sum(axis=0)
    output_block = np.trace(reshaped,axis1=1,axis2=3)
    joint = np.r_[np.linalg.eigvalsh(choi).ravel(),np.linalg.eigvalsh(failure)]
    output = np.r_[np.linalg.eigvalsh(output_block).ravel(),failure.trace().real]
    assert joint.min() >= -1e-10
    return float(entropy(output)-entropy(joint))


def channel(field, covariance, packet, momentum, dp, openings, weights):
    from quantum_transmission import recovery, single_particle_outputs

    bins = covariance.shape[0]//2
    blocks = np.zeros((bins,2,2,2,2),dtype=complex)
    for shift,weight in zip(openings,weights):
        wave = packet*np.exp(-1j*shift*momentum)*np.sqrt(dp)
        x = np.einsum('rnm,nmk->rk',field,np.stack((np.column_stack((wave.real,-wave.imag)),
                                                   np.column_stack((wave.imag,wave.real))),axis=1))
        args = np.kron(np.eye(2),x),np.kron(np.eye(2),covariance)
        result,vacuum = flagged_blocks(*args)
        if bins==1:
            two_rail,zero = single_particle_outputs(*args)
            np.testing.assert_allclose(result[0],two_rail,atol=1e-12)
            np.testing.assert_allclose(vacuum[0],zero,atol=1e-12)
        blocks += weight*result
    results = recovery(blocks.sum(axis=0),vacuum.sum(axis=0))
    pmax = results['receipt_eigenvalue_range'][-1]
    choi = blocks.transpose(0,1,3,2,4).reshape(bins,4,4)/2
    return {'maximum_receipt_probability':pmax,'zero_unassisted_capacity_by_erasure_bound':bool(pmax<=.5),
            'receipt_per_timing_bin':np.trace(choi,axis1=1,axis2=2).real.tolist(),
            'choi_per_timing_bin':[{'real':matrix.real.tolist(),'imag':matrix.imag.tolist()} for matrix in choi],
            'maximally_mixed_flagged_coherent_information_bits':flagged_information(choi),
            'coherent_information_with_timing_bins_discarded_bits':flagged_information(choi.sum(axis=0,keepdims=True)),
            **results}


def opener(mom, packet, dp, noise, order):
    nodes,weights = roots_legendre(order)
    positions = 9*nodes
    weights *= 9*np.exp(-positions**2/2)/np.sqrt(2*np.pi)
    probability_integral = weights.sum()
    weights /= probability_integral
    distribution = dp*abs(packet)**2
    differences = dp*np.arange(1-len(mom),len(mom))
    purity = distribution@fftconvolve(distribution,np.exp(-(noise*differences)**2),mode='same')
    mean = distribution@mom
    variance = distribution@(mom-mean)**2
    return OPENING+noise*positions,weights,{
        'opener_purity_after_tracing_over_payload_momentum':float(purity),
        'opener_gaussian_probability_quadrature_error':float(abs(probability_integral-1)),
        'opener_canonical_momentum_recoil_mean':float(-noise*mean),
        'opener_canonical_momentum_recoil_added_variance':float(noise**2*variance),
    }


def panel(n, limit, steps, nx, order):
    from quantum_transmission import packed

    dp = limit/n
    p = dp*(np.arange(n)+.5)
    full = affine_packet(p)
    norm = dp*np.vdot(full,full).real
    full /= np.sqrt(norm)
    emitted, emission = local_emitter(p,dp,nx)
    rows = []
    arms = {}
    for name,packet in (('analytic_affine',full),('compact_emitter_one_particle',emitted)):
        controls = [('source_off',[0.],[1.],{}),('prescribed_opening',[OPENING],[1.],{})]
        for noise in (.004,.012,.025):
            xs,ws,env = opener(p,packet,dp,noise,order)
            if name == 'analytic_affine':
                exact = quad(lambda z: np.exp(-z*z/4)/np.sqrt(np.pi)*
                             (1+(noise*z/(2*DECAY))**2)**(-2*ORDER),0,12.,epsabs=1e-12)[0]
                env['opener_exact_gamma_purity_error'] = abs(env['opener_purity_after_tracing_over_payload_momentum']-exact)
            controls.append((f'quantum_opener_sd_{noise:g}',xs,ws,env))
        arms[name] = (packet,controls)
    for coupling in (.06,.20,.55,.90,1.25,1.60):
        field,covariance,ccr = oscillator(p,dp,steps,coupling)
        print(f'{n} frequencies, {steps} kicks, oscillator coupling {coupling:g}',flush=True)
        for name,(packet,controls) in arms.items():
            for label,xs,ws,env in controls:
                rows.append({'arm':label,'preparation':name,'coupling':coupling,'commutator_residual':ccr,
                             'oscillator_covariance_one_species':packed(covariance),**env,
                             **channel(field,covariance,packet,p,dp,xs,ws)})
    return {'frequency_nodes':n,'frequency_limit':limit,'clock_steps':steps,'emitter_samples':nx,
            'opener_quadrature_order':order,'analytic_scalar_norm_before_normalizing':float(norm),
            'emission':emission,'rows':rows}


def design_search(grids):
    """Choose the physical switch on one nominal pilot, then freeze it before comparison."""
    from itertools import product

    n,limit,steps,nx,_ = grids[0]
    dp = limit/n
    p = dp*(np.arange(n)+.5)
    packet,_ = local_emitter(p,dp,nx)
    candidates = []
    for coupling,halfwidth,offset,gap_factor,chirped in product((.75,1.,1.30),(.10,.15,.20),(-.045,0.),
                                                             (.90,1.12),(False,True)):
        options = dict(halfwidth=halfwidth,offset=offset,gap_factor=gap_factor,chirped=chirped)
        field,covariance,_ = oscillator(p,dp,steps,coupling,**options)
        pilot = channel(field,covariance,packet,p,dp,[OPENING],[1.])
        candidates.append({'options':options,'coupling':coupling,
                           'pilot_receipt':pilot['receipt_maximally_mixed'],
                           'pilot_vacuum_false_receipt':pilot['vacuum_false_receipt'],
                           'pilot_coherent_information':pilot['maximally_mixed_flagged_coherent_information_bits']})
    chosen = max(candidates,key=lambda row:row['pilot_coherent_information'])
    evaluations = []
    for n,limit,steps,nx,order in grids[1:]:
        dp = limit/n
        p = dp*(np.arange(n)+.5)
        packet,_ = local_emitter(p,dp,nx)
        field,covariance,ccr = oscillator(p,dp,steps,chosen['coupling'],**chosen['options'])
        mid,weights,_ = opener(p,packet,dp,.012,order)
        wide,wide_weights,_ = opener(p,packet,dp,.025,order)
        arms = [('source_off',[0.],[1.]),('pilot_geometry',[OPENING],[1.]),
                ('offset_minus',[OPENING-.02],[1.]),('offset_plus',[OPENING+.02],[1.]),
                ('quantum_opener',mid,weights),('wide_quantum_opener',wide,wide_weights),
                ('quantum_opener_offset_minus',mid-.015,weights),('quantum_opener_offset_plus',mid+.015,weights),
                ('bimodal_opening',[OPENING-.02,OPENING+.02],[.5,.5])]
        banks = []
        for spacing in (.10,.16,.23):
            bank,cov,bank_ccr = oscillator(p,dp,2*steps,chosen['coupling'],**chosen['options'],
                                           timing_offsets=(-spacing,0.,spacing))
            banks.append({'spacing':spacing,'commutator_residual':bank_ccr,
                          'rows':[{'arm':name,**channel(bank,cov,packet,p,dp,xs,ws)} for name,xs,ws in arms]})
        evaluations.append({'frequency_nodes':n,'clock_steps':steps,'commutator_residual':ccr,
                            'rows':[{'arm':name,**channel(field,covariance,packet,p,dp,xs,ws)} for name,xs,ws in arms],
                            'fixed_timing_banks':banks})
    return {'pilot_grid':grids[0],'candidates':candidates,'chosen':chosen,'evaluations':evaluations}


def transfer_on_mean_geometry(grids, geometry, pilot, bank_offset=0., amplitudes=None):
    chosen = pilot['fixed_receiver_design']['chosen']
    options = {**chosen['options'],'offset':chosen['options']['offset']+bank_offset}
    records = []
    for (n,limit,steps,nx,_),frame in zip(grids[1:],geometry['cases'],strict=True):
        dp = limit/n
        p = dp*(np.arange(n)+.5)
        packet,_ = local_emitter(p,dp,nx)
        for item in frame['rows']:
            if amplitudes is not None and item['amplitude'] not in amplitudes:
                continue
            clocks = {'zero_opening':None,**item['clock_maps']}
            result = {'frequency_nodes':n,'geometry_resolution':frame['resolution'],'A':item['amplitude'],'rows':[]}
            for opening,clock in clocks.items():
                for spacing in (0.,.10,.16):
                    offsets = (0.,) if spacing==0. else (-spacing,0.,spacing)
                    f,cov,ccr = oscillator(p,dp,steps*len(offsets),chosen['coupling'],**options,
                                           timing_offsets=offsets,ray_map=clock)
                    result['rows'].append({'bank_offset':bank_offset,'mean_geometry':opening,'receiver_spacing':spacing,'commutator_residual':ccr,
                                           **channel(f,cov,packet,p,dp,[0.],[1.])})
            records.append(result)
    return {'pilot':chosen,'rows':records}


def transfer_with_source_noise(grids,geometry,pilot,noise):
    chosen = pilot['fixed_receiver_design']['chosen']
    records = []
    for (n,limit,steps,nx,order),frame in zip(grids[1:],geometry['cases'],strict=True):
        dp = limit/n
        p = dp*(np.arange(n)+.5)
        packet,_ = local_emitter(p,dp,nx)
        for item in frame['rows']:
            rows = []
            for spacing in (0.,.1,.16):
                offsets = (0.,) if spacing==0. else (-spacing,0.,spacing)
                field,covariance,_ = oscillator(p,dp,steps*len(offsets),chosen['coupling'],**chosen['options'],
                                                timing_offsets=offsets,ray_map=item['clock_maps']['recomputed'])
                controls = [('zero_jitter',None,0.)]
                for tube in noise['cases'][-1]['rows']:
                    value = next(r for r in tube['weak_openings'] if r['A']==item['amplitude'])
                    controls.append(('full_coupled_noise',tube['radius'],value['standard_deviation']))
                    if tube['radius']==1.08:
                        controls.append(('uncoupled_noise_control',tube['radius'],np.sqrt(value['uncoupled_variance_at_middle_clock'])))
                for name,radius,std in controls:
                    if std:
                        opens,weights,_ = opener(p,packet,dp,std,384 if order<100 else 672)
                        opens -= OPENING
                    else:
                        opens,weights = [0.],[1.]
                    rows.append({'noise':name,'radius':radius,'std_scaled_label':float(std),'spacing':spacing,
                                 **channel(field,covariance,packet,p,dp,opens,weights)})
                for tube in noise['cases'][-1]['rows']:
                    value = next(r for r in tube['weak_openings'] if r['A']==item['amplitude'])
                    geom = value.get('projected_finite_coupling_mean_geometry')
                    if geom is None:
                        continue
                    bank,cov,_ = oscillator(p,dp,steps*len(offsets),chosen['coupling'],**chosen['options'],
                                             timing_offsets=offsets,ray_map=geom['clock_map'])
                    std = geom['standard_deviation']
                    noisy_label,weights,_ = opener(p,packet,dp,std,384 if order<100 else 672)
                    for name,shifts,prior in (('projected_mean_only',[0.],[1.]),
                                              ('projected_mean_and_noise',noisy_label-OPENING,weights)):
                        rows.append({'noise':name,'radius':tube['radius'],'std_scaled_label':std if len(shifts)>1 else 0.,
                                     'spacing':spacing,**channel(bank,cov,packet,p,dp,shifts,prior)})
            records.append({'frequency_nodes':n,'A':item['amplitude'],'rows':rows})
    return {'pilot':chosen,'rows':records,
            'scope':'Independent Gaussian transfer of the finite-tube clock covariance onto either the loaded horizon mean ray map or its own projected finite-coupling mean geometry. Retains the middle-clock common label jitter.'}


def main():
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent/'btz-boundary-passage'))
    from quantum_transmission import verify_fock_integral

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output',type=Path)
    parser.add_argument('--smoke',action='store_true')
    parser.add_argument('--receiver-design',action='store_true')
    parser.add_argument('--mean-clock-map',nargs=2,type=Path,metavar=('GEOMETRY','PILOT'))
    parser.add_argument('--bank-offset',type=float,default=0.,help='extra clock shift added to the chosen bank offset (mean-clock-map only)')
    parser.add_argument('--amplitudes',type=float,nargs='+',default=None,help='restrict mean-clock-map to these A')
    parser.add_argument('--source-noise',nargs=3,type=Path,metavar=('GEOMETRY','PILOT','NOISE'))
    args = parser.parse_args()
    verify_fock_integral()
    grids = [(350,1800.,450,600,48)] if args.smoke else [(800,2400.,900,1051,64),
                                                       (1440,3600.,1600,1801,88),
                                                       (2450,4900.,2600,2401,112)]
    tail = betainc(ORDER+.5,.5,1/(1+(.04/DECAY)**2))
    early = .5*betainc(ORDER+.5,.5,1/(1+(CENTER/DECAY)**2))
    report = {'mechanics_status':'pass','model':'Chiral derivative field, compact current detector, and one-degree-of-freedom eikonal opening.',
              'station_center':STATION_CENTER,'station_gap':OSCILLATOR_GAP,'mean_shift':OPENING,
              'analytic_affine_packet':{'scaled_mean_momentum':MEAN_MOMENTUM,
                                       'affine_energy_outside_original_interval':float(tail),
                                       'affine_energy_at_negative_V':float(early)},
              'analytic_affine_shape_order':ORDER}
    if args.source_noise:
        geometry,pilot,noise = [json.loads(path.read_text()) for path in args.source_noise]
        report['finite_tube_noise_on_mean_boundary_clock'] = transfer_with_source_noise(grids,geometry,pilot,noise)
    elif args.mean_clock_map:
        if len(grids)<3:
            parser.error('Transfer on the mean geometry requires the two refined detector grids.')
        geometry,pilot = [json.loads(path.read_text()) for path in args.mean_clock_map]
        report['receiver_on_mean_boundary_clock'] = transfer_on_mean_geometry(grids,geometry,pilot,args.bank_offset,args.amplitudes)
    elif args.receiver_design:
        if len(grids)<3:
            parser.error('Receiver design requires nominal and held-out grids.')
        report['fixed_receiver_design'] = design_search(grids)
    else:
        report['cases'] = [panel(*grid) for grid in grids]
    with args.output.open('x') as stream:
        json.dump(report,stream,indent=2,allow_nan=False)
        stream.write('\n')


if __name__ == '__main__':
    main()
