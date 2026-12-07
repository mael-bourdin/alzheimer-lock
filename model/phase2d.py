import numpy as np, lockmodel as m
p=m.BASE
def F(T,s,af):
    A=p["A50"]*(s/(1-s+1e-12))**0.25; I=p["kI"]*(p["aI"]*A*s+T)/p["dI"]
    return af*p["a0"]*(p["bA"]*s+p["bT"]*T/(T+p["K"]))*(1+I)*1.15*(1-T)-p["kap"]
Tg=np.linspace(1e-4,0.999,3000)
afs=np.linspace(0.2,1.2,101); ss=np.linspace(0,0.9,91)
out=open("../data/phase2d.dat","w"); out.write("af s state\n")
crit=[]
for af in afs:
    for s in ss:
        f=F(Tg,s,af); healthy=F(1e-4,s,af)<0
        idx=np.where((f[:-1]>0)&(f[1:]<=0))[0]   # stable nonzero roots
        dis=len(idx)>0
        st=0 if healthy and not dis else (1 if healthy and dis else 2)
        out.write(f"{af:.3f} {s:.3f} {st}\n")
    out.write("\n")
for s in [0.0,0.1,0.2]:
    lo,hi=0.2,1.2
    for _ in range(40):
        mid=(lo+hi)/2; f=F(Tg,s,mid); dis=((f[:-1]>0)&(f[1:]<=0)).any()
        hi,lo=(mid,lo) if dis else (hi,mid)
    print("s",s,"disease attractor vanishes below alpha factor",round(lo,3))
