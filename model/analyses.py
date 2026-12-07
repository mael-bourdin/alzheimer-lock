import numpy as np, itertools, lockmodel as m, os, time
D = "../data"; os.makedirs(D, exist_ok=True)
Z = np.zeros(7); HOR = 90.0
def sv(name, header, rows):
    with open(f"{D}/{name}", "w") as f:
        f.write(header + "\n")
        for r in rows: f.write(" ".join(f"{v:.4g}" if isinstance(v, (float, np.floating)) else str(v) for v in r) + "\n")

# 1. regional trajectories, e3/e4 male, untreated
r = m.run(Z, g=1, keep=True)
rows = [[t] + list(T[0]) + [A[0].mean(), L[0]] for t, A, T, I, N, L in r["tr"]]
sv("traj.dat", "t " + " ".join(m.REG) + " Amean loss", rows)
print("traj", r["mci"], r["dem"])

# 2. bifurcation of single node: equilibria T* vs amyloid gate s
p = m.BASE
def F(T, s, kfac=1.0, afac=1.0):
    A = p["A50"] * (s / (1 - s + 1e-12)) ** 0.25
    I = p["kI"] * (p["aI"] * A * s + T) / p["dI"]
    return afac * p["a0"] * (p["bA"] * s + p["bT"] * T / (T + p["K"])) * (1 + I) * 1.15 * (1 - T) - kfac * p["kap"]
for tag, kf, af in [("base", 1, 1), ("aso", 1, 0.55)]:
    st, un = [], []
    Tg = np.linspace(1e-4, 0.999, 4000)
    for s in np.linspace(0, 0.99, 400):
        f = F(Tg, s, kf, af); idx = np.where(np.sign(f[:-1]) != np.sign(f[1:]))[0]
        for i in idx:
            (st if f[i] > 0 else un).append([s, Tg[i]])
        if F(1e-4, s, kf, af) < 0: st.append([s, 0.0])   # healthy state stable
    sv(f"bif_{tag}_stable.dat", "s T", st); sv(f"bif_{tag}_unstable.dat", "s T", un)

# 3. brute force over 3^7 codes
L3 = [0, 0.5, 1]
codes = np.array(list(itertools.product(L3, repeat=7)))
dose = codes.sum(1); ndial = (codes > 0).sum(1)
ages = np.arange(45, 86, 2.5)
DIAL = ["Abeta", "ASO", "Ab-tau", "Micro", "Clear", "Risk", "Hyper"]
feas_rows, best_rows = [], []
t = time.time()
for g in [0, 1, 2]:
    for a0 in ages:
        rr = m.run(codes, g=g, t0=a0)
        ok = ~(rr["mci"] < HOR)
        okd = ~(rr["dem"] < HOR)
        frac = ok.mean(); fracd = okd.mean()
        if ok.any():
            j = np.where(ok)[0][np.lexsort((dose[ok], ndial[ok]))[0]]
            nd = ndial[j]; lab = "+".join(f"{DIAL[k]}{'' if codes[j,k]==1 else '/2'}" for k in range(7) if codes[j, k] > 0) or "none"
        else:
            nd = -1; lab = "none-opens"
        feas_rows.append([g, a0, frac, fracd, nd]); best_rows.append([g, a0, frac, nd, lab])
        print(g, a0, round(frac, 3), round(fracd, 3), nd, lab, round(time.time() - t))
sv("feasible.dat", "g age frac fracdem ndial", feas_rows)
for g in [0, 1, 2]:
    sv(f"feasible_g{g}.dat", "age frac fracdem ndial", [r[1:] for r in feas_rows if r[0] == g])
sv("bestcodes.dat", "g age frac ndial code", best_rows)

# 4. dose needed vs delay: min ASO dose (with full anti-amyloid) to stay MCI-free to 90, e4/e4 and e3/e4
rows = []
uTs = np.linspace(0, 1, 41)
for g in [1, 2]:
    for a0 in ages:
        cs = np.zeros((len(uTs), 7)); cs[:, 0] = 1; cs[:, 1] = uTs
        rr = m.run(cs, g=g, t0=a0); ok = ~(rr["mci"] < HOR)
        rows.append([g, a0, uTs[ok][0] if ok.any() else np.nan])
for g in [1, 2]:
    sv(f"dose_g{g}.dat", "age uT", [r[1:] for r in rows if r[0] == g and not np.isnan(r[2])])
print("dose", rows)

# 5. limited-duration anti-amyloid (start 60): onset vs duration
rows = []
for dur in [0, 1, 2, 3, 4, 6, 8, 10, 15, 20, 40]:
    rr = m.run([[1, 0, 0, 0, 0, 0, 0]], g=2, t0=60, t1=60 + dur)
    rows.append([dur, rr["mci"][0] if not np.isnan(rr["mci"][0]) else 100.0])
sv("duration.dat", "dur mci", rows); print("duration", rows)

# 6. tornado: onset shift relative to e3/e4 male untreated
base = m.run(Z, g=1)["mci"][0]
def sh(**kw):
    c = kw.pop("c", Z); x = m.run(c, g=1, **kw)["mci"][0]
    return (100.0 if np.isnan(x) else x) - base
items = [
 ("Female sex (assumed APOE4 x sex interaction)", sh(female=True)),
 ("Low cognitive reserve (threshold -20%)", sh(reserve=-0.2)),
 ("High cognitive reserve (threshold +30%)", sh(reserve=0.3)),
 ("LATE/TDP-43 co-pathology", sh(tdp=1.0)),
 ("Peripheral sink: +30% clearance from age 30", sh(sink=0.3)),
 ("Anti-hyperexcitability from 60", sh(c=[0,0,0,0,0,0,1], t0=60)),
 ("Anti-tau antibody (spread only) from 65", sh(c=[0,0,1,0,0,0,0], t0=65)),
 ("Tau ASO (production) from 65", sh(c=[0,1,0,0,0,0,0], t0=65)),
 ("Anti-amyloid from 65", sh(c=[1,0,0,0,0,0,0], t0=65)),
 ("Anti-amyloid from 75", sh(c=[1,0,0,0,0,0,0], t0=75)),
 ("Anti-amyloid + ASO from 75", sh(c=[1,1,0,0,0,0,0], t0=75)),
]
with open(f"{D}/tornado.dat", "w") as f:
    f.write("y shift label\n")
    for i, (l, v) in enumerate(items): f.write(f"{i} {v:.2f} {{{l}}}\n")
print("base", base); [print(l, round(v, 1)) for l, v in items]

# 7. early warning signals: reduced 1-node SDE with slowly rising gate
rng = np.random.default_rng(1)
dt = 0.01; tt = np.arange(0, 60, dt); s_t = np.clip(0.02 + tt / 60 * 0.5, 0, 0.99)
R = 300; X = np.zeros((R, len(tt))); x = np.full(R, 0.003)
for k in range(len(tt)):
    s = s_t[k]
    A = p["A50"] * (s / (1 - s)) ** 0.25; I = p["kI"] * (p["aI"] * A * s + x) / p["dI"]
    drift = p["a0"] * (p["bA"] * s + p["bT"] * x / (x + p["K"])) * (1 + I) * 1.15 * (x + 1e-4) * (1 - x) - p["kap"] * x
    x = np.clip(x + drift * dt + 0.006 * np.sqrt(dt) * rng.standard_normal(R), 0, 1); X[:, k] = x
# tipping time per realization: x crosses 0.3
tip = np.array([tt[np.argmax(X[i] > 0.3)] if (X[i] > 0.3).any() else np.nan for i in range(R)])
# quarterly sampling with assay noise, rolling window of 5 y (20 samples), residuals after linear detrend
q = int(0.25 / dt); samp = X[:, ::q] + 0.002 * rng.standard_normal(X[:, ::q].shape); ts = tt[::q]
w = 20; var = np.full(samp.shape, np.nan); ac = np.full(samp.shape, np.nan)
for i in range(R):
    for k in range(w, samp.shape[1]):
        y = samp[i, k - w:k]; xx = np.arange(w); res = y - np.polyval(np.polyfit(xx, y, 1), xx)
        var[i, k] = res.var(); ac[i, k] = np.corrcoef(res[:-1], res[1:])[0, 1]
# align on each realization's tipping time
rel = np.arange(-25, 0.01, 0.25); V, AC = [], []
for rt in rel:
    vv, aa = [], []
    for i in range(R):
        if np.isnan(tip[i]): continue
        k = int(round((tip[i] + rt) / 0.25))
        if 0 <= k < samp.shape[1] and not np.isnan(var[i, k]): vv.append(var[i, k]); aa.append(ac[i, k])
    V.append(np.median(vv) if vv else np.nan); AC.append(np.median(aa) if aa else np.nan)
V = np.array(V); sv("ews.dat", "rel var ac", [[a, b / np.nanmax(V), c] for a, b, c in zip(rel, V, AC)])
print("tip median", np.nanmedian(tip), "frac tipped", np.mean(~np.isnan(tip)))
