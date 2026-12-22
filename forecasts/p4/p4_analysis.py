"""P4 (Saka Law): baseline, suite ceiling, false-positive rate and power.
Usage: python p4_analysis.py   (numpy only; writes p4_results.json; fixed seed)
Units: time in years, log2(50% horizon in minutes); slope = doublings/year.
ratio = doubling time in window / doubling time in baseline (<1 = faster)."""
import csv, datetime as dt, json, pathlib
import numpy as np
HERE = pathlib.Path(__file__).parent
SEED, N = 20261222, 20000
FREEZE = dt.date(2026, 12, 31)
MRE = 0.75          # minimum relevant effect: doubling time 25% shorter (judgement)
TAU = 0.5           # years, noise correlation time (assumption)
yr = lambda s: (dt.date.fromisoformat(s) - FREEZE).days / 365.25

def ols(t, y):
    """Slope and its standard error along the last axis."""
    tc = t - t.mean(-1, keepdims=True); sxx = (tc**2).sum(-1)
    b = (tc * y).sum(-1) / sxx
    r = y - y.mean(-1, keepdims=True) - b[..., None] * tc
    return b, np.sqrt((r**2).sum(-1) / (t.shape[-1] - 2) / sxx), r

rows = json.loads((HERE/'data/metr_q4_2026_combined.json').read_text('utf-8'))['panels'][0]['tables'][0]['rows']
fr = [r for r in rows if r['frontier']]
tb = np.array([yr(r['released']) for r in fr]); yb = np.log2([r['horizon_minutes'] for r in fr])
b0, se0, res = ols(tb, yb); sd = float(np.sqrt((res**2).sum()/(len(tb)-2)))
level = lambda t: yb.mean() + b0*(t - tb.mean())
LONGEST = 12000.0; usable = LONGEST*16/30      # METR's own TH1.1 cut: 16 h of 30 h
date_at = lambda m: str(FREEZE + dt.timedelta(days=float((np.log2(m)-yb.mean())/b0 + tb.mean())*365.25))
out = dict(seed=SEED, sims=N, baseline=dict(n=len(tb), first=fr[0]['released'], last=fr[-1]['released'],
    doubling_months=12/b0, residual_sd_log2=sd, slope_se_rel=se0/b0),
    ceiling=dict(longest_task_min=LONGEST, usable_min=usable, trend_reaches_usable=date_at(usable), trend_reaches_longest=date_at(LONGEST)),
    horizon_needed_years_of_work_2000h={f'{w}y': float(2**level(w)/60/2000) for w in (1,2,3,5)})

rng = np.random.default_rng(SEED)
def noise(t, ou):
    if not ou: return rng.normal(0, sd, t.shape)
    o = np.argsort(t, -1); ts = np.take_along_axis(t, o, -1); e = np.empty_like(ts)
    e[:, 0] = rng.normal(0, sd, len(t))
    for i in range(1, t.shape[1]):
        a = np.exp(-(ts[:, i]-ts[:, i-1])/TAU); e[:, i] = a*e[:, i-1] + sd*np.sqrt(1-a*a)*rng.normal(size=len(t))
    r = np.empty_like(e); np.put_along_axis(r, o, e, -1); return r
def sim(w, per_year, ratio=1.0, drift=0.0, ou=True):
    """Estimated ratio and its upper 90%-interval bound. drift = log-sd of the true ratio
    across regimes or task suites with no real acceleration."""
    n = max(4, round(w*per_year)); T = np.concatenate([np.tile(tb, (N, 1)), rng.uniform(0, w, (N, n))], 1)
    true = ratio*np.exp(rng.normal(0, drift, N)) if drift else np.full(N, ratio)
    E = noise(T, ou); k = len(tb)
    sb, eb, _ = ols(T[:, :k], b0*T[:, :k]+E[:, :k]); sw, ew, _ = ols(T[:, k:], (b0/true)[:, None]*T[:, k:]+E[:, k:])
    ok = sw > 0; r = np.where(ok, sb/np.where(ok, sw, 1), np.inf)
    hi = np.where(ok, r*np.exp(1.645*np.sqrt((eb/sb)**2+(ew/np.where(ok, sw, 1))**2)), np.inf)
    return r, hi
tab = []
for ou in (True, False):
  for per_year in (5, 10):
    for drift in (0.0, 0.15, 0.30):
      for w in (1, 2, 3, 5):
        r, hi = sim(w, per_year, 1.0, drift, ou); q = float(np.quantile(r, .05)); thr = min(q, MRE)
        row = dict(noise='correlated' if ou else 'white', models_per_year=per_year, drift=drift, window_y=w,
                   null_q05=q, threshold=thr, fp_interval_only=float((hi < 1).mean()), fp_full_rule=float(((r <= thr) & (hi < 1)).mean()))
        for a in (0.75, 0.67, 0.5):
            r, hi = sim(w, per_year, a, drift, ou); row[f'power_{a}'] = float(((r <= thr) & (hi < 1)).mean())
        tab.append(row)
out['simulation'] = tab
# Fixed candidate thresholds: worst and best case over noise type, cadence and drift
fixed = []
for w in (1, 2, 3):
  for thr in (0.75, 0.60):
    cells = {}
    for a in (1.0, 0.75, 0.67, 0.5):
        v = []
        for ou in (True, False):
          for per_year in (5, 10):
            for drift in (0.0, 0.15, 0.30):
                r, hi = sim(w, per_year, a, drift, ou); v.append(float(((r <= thr) & (hi < 1)).mean()))
        cells[str(a)] = [min(v), max(v)]
    fixed.append(dict(window_y=w, threshold=thr, pass_probability_by_true_ratio=cells))
out['fixed_thresholds'] = fixed
# Secondary series: Epoch ECI public frontier (running maximum) since reasoning models
C = sorted((r['date'], float(r['eci'])) for r in csv.DictReader((HERE/'data/epoch_eci_2026-12-22.csv').open(encoding='utf-8')) if r['date'] and r['eci'])
m, E = -1, []
for d, v in C:
    if v > m: m = v; E.append((d, v))
E = [(yr(d), v) for d, v in E if d >= '2024-09-01']; s, e, _ = ols(*map(np.array, zip(*E)))
out['eci_secondary'] = dict(n=len(E), points_per_year=float(s), se=float(e), last_update='2026-12-22')
(HERE/'p4_results.json').write_text(json.dumps(out, indent=1, default=float), 'utf-8', newline='\n')
if __name__ == '__main__':
    print(json.dumps({k: v for k, v in out.items() if k not in ('simulation', 'fixed_thresholds')}, indent=1, default=float))
    for r in fixed: print(r['window_y'], r['threshold'], {k: [round(x, 3) for x in v] for k, v in r['pass_probability_by_true_ratio'].items()})
    for r in tab: print(*[f'{v:.3f}' if isinstance(v, float) else v for v in r.values()], sep='\t')
