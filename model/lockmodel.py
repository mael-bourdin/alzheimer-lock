"""Minimal network model of Alzheimer's disease ("combination lock" model).

Qualitative, illustrative model. Not calibrated to individual data.
State per region i: A (amyloid), T (tau), I (microglial activation), N (neuronal integrity).
Batch dimension S lets many intervention codes run at once.
"""
import numpy as np

REG = ["EC", "HIP", "ITG", "LTC", "PCC", "IPL", "PFC", "PRIM"]
n = len(REG)
W = np.zeros((n, n))
for a, b, w in [("EC","HIP",1.0),("EC","ITG",0.6),("HIP","ITG",0.4),("HIP","PCC",0.4),
                ("ITG","LTC",0.6),("ITG","IPL",0.3),("PCC","IPL",0.7),("PCC","PFC",0.5),
                ("LTC","PFC",0.4),("IPL","PFC",0.4),("IPL","PRIM",0.25),("PFC","PRIM",0.25)]:
    i, j = REG.index(a), REG.index(b); W[i, j] = W[j, i] = w
# relative amyloid production (association / default-mode cortex first, allocortex & primary late)
PROD = np.array([0.55, 0.55, 0.9, 1.0, 1.15, 1.1, 1.05, 0.6])
# cognitive weight (memory network dominates early symptoms)
COGW = np.array([2.0, 2.5, 1.2, 1.0, 1.0, 1.0, 1.0, 0.5])
# TDP-43 (LATE) co-pathology targets limbic regions
TDPW = np.array([1.0, 1.0, 0.3, 0.2, 0, 0, 0.1, 0])

BASE = dict(c0=0.2, dec=0.02, p0=0.1, gI=0.3, A50=1.0, kA=1.2,
            a0=0.2, bA=1.0, bT=0.8, K=0.1, kap=0.075, eps=0.0001, part=0.03,
            rho=0.04, eta=1.5, kI=0.3, aI=0.4, dI=0.5, kN=0.05, lam=0.6,
            kD=0.03, sexF=0.12, thMCI=0.15, thDEM=0.30)
APO = {0: 1.0, 1: 0.82, 2: 0.66}

def run(codes, g=1, t0=200.0, t1=1e9, female=False, reserve=0.0, tdp=0.0, sink=0.0,
        noise=0.0, seed=0, keep=False, P=None, dt=0.02, t_end=100.0, gate_override=None):
    """codes: array (S,7) of dials in [0,1]: uA,uT(ASO),uS(anti-tau antibody),uI,uV,uR,uH.
    Returns dict with onset ages (S,) for MCI and dementia, and optional traces."""
    p = dict(BASE); p.update(P or {})
    codes = np.atleast_2d(np.asarray(codes, float)); S = codes.shape[0]
    uA, uT, uS, uI, uV, uR, uH = codes.T
    rng = np.random.default_rng(seed)
    A = np.full((S, n), 0.45 * PROD); T = np.zeros((S, n)); I = np.zeros((S, n)); N = np.ones((S, n))
    mci = np.full(S, np.nan); dem = np.full(S, np.nan)
    Lap = np.diag(W.sum(1)) - W
    ecmask = np.zeros(n); ecmask[0] = 1
    tr = []
    steps = int(round((t_end - 30) / dt))
    for k in range(steps + 1):
        t = 30 + k * dt
        on = ((t >= t0) & (t < t1)) * 1.0
        u = lambda x: (x * on)[:, None]
        C = p["c0"] * max(0.3, 1 - p["dec"] * (t - 30)) * APO[g] * (1 + 0.5 * u(uV)) * (1 + sink)
        prod = p["p0"] * PROD * (1 + p["gI"] * I) * (1 - 0.25 * u(uR))
        dA = prod - C * A - p["kA"] * u(uA) * A
        s = A**4 / (A**4 + p["A50"]**4) if gate_override is None else gate_override(t) * np.ones_like(A)
        alpha = p["a0"] * (p["bA"] * s + p["bT"] * T / (T + p["K"])) * (1 + I) \
                * (1 + 0.15 * g) * (1 + (p["sexF"] * g if female else 0)) * (1 - 0.6 * u(uT))
        H = s * (1 - 0.8 * u(uH))                       # amyloid-driven hyperexcitability
        rel = T * (1 + p["eta"] * H)                     # activity-dependent release
        spread = p["rho"] * (1 - 0.7 * u(uS)) * (rel @ W - W.sum(1) * rel)
        part = p["part"] * (t - 30) / 70 * ecmask        # age-related EC tauopathy (PART), amyloid-independent
        dT = alpha * (T + p["eps"] * s) * (1 - T) - p["kap"] * T + spread + part * (1 - T)
        dI = p["kI"] * (1 - 0.7 * u(uI)) * (p["aI"] * A * s + T) - p["dI"] * I
        D = tdp / (1 + np.exp(-(t - 80) / 3))
        dN = -p["kN"] * T * (1 + p["lam"] * I) * N * (1 - 0.2 * u(uR)) - p["kD"] * D * TDPW * N
        A = A + dA * dt; T = np.clip(T + dT * dt, 0, 1); I = I + dI * dt; N = N + dN * dt
        if noise:
            T = np.clip(T + noise * np.sqrt(dt) * rng.standard_normal(T.shape) * (T + 0.01), 0, 1)
        loss = ((1 - N) * COGW).sum(1) / COGW.sum()
        m1 = np.isnan(mci) & (loss > p["thMCI"] * (1 + reserve)); mci[m1] = t
        m2 = np.isnan(dem) & (loss > p["thDEM"] * (1 + reserve)); dem[m2] = t
        if keep and k % 25 == 0:
            tr.append((t, A.copy(), T.copy(), I.copy(), N.copy(), loss.copy()))
    return dict(mci=mci, dem=dem, tr=tr)
