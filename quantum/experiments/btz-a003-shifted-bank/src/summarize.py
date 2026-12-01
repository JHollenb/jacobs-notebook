import json,sys
for f in sys.argv[1:]:
    d=json.load(open(f))['receiver_on_mean_boundary_clock']
    for r in d['rows']:
        for x in r['rows']:
            if x['receiver_spacing']!=0.1: continue
            ci=x['maximally_mixed_flagged_coherent_information_bits']
            print(f.split('/')[-1],'n=%d'%r['frequency_nodes'],'A=%g'%r['A'],'off=%s'%x.get('bank_offset',0),x['mean_geometry'],
              'receipt=%.4f%%'%(100*x['maximum_receipt_probability']) ,'maxmixed_receipt=%.4f%%'%(100*x['receipt_maximally_mixed']),'CI=%.4f'%ci,
              'Bell=%.5f'%x['bell_fidelity_conditioned_on_one_particle'],'vac=%.3e'%x['vacuum_false_receipt'])
