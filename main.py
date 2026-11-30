import os,json
_=os.getenv('MAKEFUN_INPUT_DIR','/input')
n,=os.listdir(_)
T,V=zip(*[_ for _ in zip(*json.load(open(_+'/'+n)).values())if _[-1]>.13]or[[0,0]])
_=bytes(_>1.15*sorted(V)[len(V)//4] for _ in V).find(6*b'\1')
json.dump({'label':'insufficient_data'if T[-1]<14+T[0] else'no_change'if _<0 else'spike_recovery'if V[-1]<.77*V[5+_] else'sustained_rise'if V[-1]>1.7*V[5+_] else'step_stable','onset_time':T[_]if~_ and T[-1]>=14+T[0] else None},open(os.getenv('MAKEFUN_OUTPUT_DIR','/output')+'/'+n[:~1]+'out','w'))
