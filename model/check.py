import numpy as np, lockmodel as m, sys, json
P=json.loads(sys.argv[1]) if len(sys.argv)>1 else {}
z=np.zeros(7)
for g in [0,1,2]:
  for f in [False,True]:
    r=m.run(z,g=g,female=f,keep=True,P=P)
    ages={}
    for t,A,T,I,N,L in r['tr']:
      for i,nm in enumerate(m.REG):
        if nm not in ages and T[0,i]>0.2: ages[nm]=round(t)
    apos=next((round(t) for t,A,T,I,N,L in r['tr'] if A[0].mean()>0.9),None)
    ec60=[T[0,0] for t,A,T,I,N,L in r['tr'] if abs(t-60)<0.3][0]
    print(g,'F' if f else 'M','A+',apos,'MCI',np.round(r['mci'],1),'DEM',np.round(r['dem'],1),'EC@60 %.2f'%ec60,ages)
