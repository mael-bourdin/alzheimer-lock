import numpy as np, lockmodel as m
p=m.BASE
def F(T,s,af):
    A=p["A50"]*(s/(1-s+1e-12))**0.25; I=p["kI"]*(p["aI"]*A*s+T)/p["dI"]
    return af*p["a0"]*(p["bA"]*s+p["bT"]*T/(T+p["K"]))*(1+I)*1.15*(1-T)-p["kap"]
Tg=np.linspace(1e-4,0.999,3000)
rows=[]
for s in np.linspace(0,0.9,46):
    lo,hi=0.0,3.0   # af below which no disease attractor
    for _ in range(40):
        mid=(lo+hi)/2; f=F(Tg,s,mid); dis=((f[:-1]>0)&(f[1:]<=0)).any()
        hi,lo=(mid,lo) if dis else (hi,mid)
    a_dis=lo
    a_heal=p["kap"]/F(1e-4,s,1.0).__add__(p["kap"]) if s>0 else 9.9  # healthy unstable above this af
    rows.append((s,min(a_dis,1.2),min(max(a_heal,0.2),1.2)))
with open("../data/phase_bounds.dat","w") as f:
    f.write("s adis aheal\n")
    for r in rows: f.write("%.3f %.4f %.4f\n"%r)
print(rows[:3],rows[-3:])
