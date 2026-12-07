import numpy as np, lockmodel as m
D="../data"; p=m.BASE
# effective reproduction number per region along untreated e3/e4 trajectory
r=m.run(np.zeros(7),g=1,keep=True)
rows=[]
for t,A,T,I,N,L in r["tr"]:
    s=A[0]**4/(A[0]**4+1)
    R=p["a0"]*(p["bA"]*s+p["bT"]*T[0]/(T[0]+p["K"]))*(1+I[0])*1.15*(1-T[0])/p["kap"]
    rows.append([t]+list(R))
with open(f"{D}/rtau.dat","w") as f:
    f.write("t "+" ".join(m.REG)+"\n")
    for x in rows: f.write(" ".join(f"{v:.4g}" for v in x)+"\n")
for nm in ["EC","ITG","PCC"]:
    i=m.REG.index(nm)+1; tc=next(x[0] for x in rows if x[i]>1); print("R>1",nm,round(tc,1))
# point of no return: latest start age where all dials at full strength keep MCI-free to 90
FULL=np.ones((1,7))
def last_rescue(g,P=None):
    lo,hi=40.0,95.0
    for _ in range(12):
        mid=(lo+hi)/2; x=m.run(FULL,g=g,t0=mid,P=P)["mci"][0]
        if np.isnan(x) or x>=90: lo=mid
        else: hi=mid
    return lo
def onset(g,P=None):
    x=m.run(np.zeros(7),g=g,P=P)["mci"][0]; return 100.0 if np.isnan(x) else x
for g in [0,1,2]:
    print("g",g,"onset",round(onset(g),1),"last rescue (all dials)",round(last_rescue(g),1))
# sensitivity of the gap (onset - last rescue) to +-25% in each parameter, e3/e4
keys=["c0","dec","p0","gI","A50","kA","a0","bA","bT","K","kap","part","rho","eta","kI","aI","dI","kN","lam"]
b_on=onset(1); b_lr=last_rescue(1); rows=[]
for k in keys:
    gaps=[]
    for f in [0.75,1.25]:
        P={k:p[k]*f}; on=onset(1,P); lr=last_rescue(1,P); gaps.append(on-lr)
        rows.append([k,f,on,lr,on-lr])
    print(k,[round(g,1) for g in gaps])
with open(f"{D}/sens.dat","w") as f:
    f.write("param factor onset lastrescue gap\n")
    for x in rows: f.write(f"{x[0]} {x[1]} {x[2]:.2f} {x[3]:.2f} {x[4]:.2f}\n")
gaps=np.array([x[4] for x in rows if x[2]<100]); print("base gap",round(b_on-b_lr,1),"range",gaps.min().round(1),gaps.max().round(1),"n",len(gaps))
# sensitivity of propagation-targeting interventions to rho
for rf in [1,3]:
    P={"rho":p["rho"]*rf,"part":p["part"]/rf}
    b=onset(1,P)
    a=m.run([[0,0,1,0,0,0,0]],g=1,t0=65,P=P)["mci"][0]; h=m.run([[0,0,0,0,0,0,1]],g=1,t0=60,P=P)["mci"][0]
    print("rho x",rf,"onset",round(b,1),"antibody",round(a-b,1),"antihyper",round(h-b,1))
