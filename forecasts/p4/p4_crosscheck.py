"""P4 cross-check: second implementation (batched Cholesky + closed-form slope weights),
sharing no code with p4_analysis.py, plus METR task-sampling uncertainty.
Usage: python p4_crosscheck.py   (numpy only; writes p4_crosscheck.json)
Two-year window. ratio = window / baseline doubling time.
rho = correlation of the task-sampling error between baseline and window slopes
(same suite, but the window is scored mostly on longer tasks)."""
import itertools, json, math, os, pathlib
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")   # one thread per worker process
from concurrent.futures import ProcessPoolExecutor
from datetime import date
import numpy as np
HERE = pathlib.Path(__file__).parent
N, CHUNK, W, TAU = 100_000, 20_000, 2.0, 0.5
panel = json.loads((HERE/'data/metr_q4_2026_combined.json').read_text('utf-8'))['panels'][0]
tables = {t['name']: t['rows'] for t in panel['tables']}
fr = [r for r in tables['models'] if r['frontier']]
TB = np.array([(date.fromisoformat(r['released']) - date(2026, 12, 31)).days/365.25 for r in fr])
Y = np.array([math.log2(r['horizon_minutes']) for r in fr])
SLOPE, ICPT = np.polyfit(TB, Y, 1); SD = math.sqrt(((Y - ICPT - SLOPE*TB)**2).sum()/(len(Y)-2))
tr = tables['frontier trends'][0]
METR_LOGSD = math.log(tr['doubling_months_high_95']/tr['doubling_months_low_95'])/3.92
THR = [round(x, 2) for x in np.arange(0.40, 0.76, 0.01)]

def draw(rng, T, ou):
    z = rng.standard_normal(T.shape)
    if not ou: return SD*z
    C = np.exp(-np.abs(T[:, :, None]-T[:, None, :])/TAU) + 1e-9*np.eye(T.shape[1])
    return SD*np.einsum('nij,nj->ni', np.linalg.cholesky(C), z)
def slope(T, E, b):
    c = T - T.mean(1, keepdims=True); S = (c*c).sum(1); d = (c*E).sum(1)/S
    r = E - E.mean(1, keepdims=True) - d[:, None]*c
    return b + d, np.sqrt((r*r).sum(1)/(T.shape[1]-2)/S)
def model_logsd():
    rng = np.random.default_rng(1); T = np.tile(TB, (N, 1))
    return float(np.std(np.log(slope(T, draw(rng, T, True), SLOPE)[0])))
def cell(a):
    i, ou, k, drift, rho, true, tsd = a
    rng = np.random.default_rng([20261222, i]); R, H = [], []
    for _ in range(N//CHUNK):
        n = CHUNK; T = np.c_[np.tile(TB, (n, 1)), rng.uniform(0, W, (n, k))]; E = draw(rng, T, ou); m = len(TB)
        bw = SLOPE/(true*np.exp(drift*rng.standard_normal(n)))
        sb, eb = slope(T[:, :m], E[:, :m], np.full(n, SLOPE)); sw, ew = slope(T[:, m:], E[:, m:], bw)
        g = 0.0
        if rho is not None: g = tsd*math.sqrt(2*(1-rho))*rng.standard_normal(n)
        ok = (sw > 0) & (sb > 0); s = np.where(ok, sw, 1.0)
        r = np.where(ok, sb/s*np.exp(g), np.inf); R.append(r)
        H.append(np.where(ok, r*np.exp(1.645*np.sqrt((eb/sb)**2+(ew/s)**2)), np.inf))
    r, h = np.concatenate(R), np.concatenate(H)
    return dict(noise='correlated' if ou else 'white', models=k, drift=drift, rho=rho, true_ratio=true,
                pass_by_threshold={str(t): float(((r <= t) & (h < 1)).mean()) for t in THR})
if __name__ == '__main__':
    msd = model_logsd(); tsd = math.sqrt(max(0, METR_LOGSD**2 - msd**2))
    grid = list(itertools.product((True, False), (10, 20), (0.0, 0.15, 0.30), (None, 0.5, 0.0), (1.0, 0.75, 0.67, 0.5)))
    with ProcessPoolExecutor(min(8, max(1, (os.cpu_count() or 2) - 2))) as ex: cells = list(ex.map(cell, [(i, *g, tsd) for i, g in enumerate(grid)]))
    def rng_(true, thr, rho, drifts): 
        v = [c['pass_by_threshold'][str(thr)] for c in cells if c['true_ratio'] == true and c['rho'] in rho and c['drift'] in drifts]
        return [min(v), max(v)]
    S = {}
    for name, rho, dr in (('original_no_task_error', (None,), (0.0, .15, .30)), ('task_error_drift_0', (.5, 0.0), (0.0,)),
                          ('task_error_drift_0.15', (.5, 0.0), (.15,)), ('task_error_drift_0.30', (.5, 0.0), (.30,))):
        S[name] = {str(t): {str(a): rng_(a, t, rho, dr) for a in (1.0, .75, .67, .5)} for t in (0.60, 0.55, 0.50, 0.45)}
        S[name]['largest_threshold_fp_le_5pct'] = max((t for t in THR if rng_(1.0, t, rho, dr)[1] <= .05), default=None)
    out = dict(sims_per_scenario=N, baseline_doubling_months=12/SLOPE, residual_sd=SD, metr_logsd_doubling=METR_LOGSD,
               model_noise_logsd=msd, task_logsd=tsd, summary=S, cells=cells)
    (HERE/'p4_crosscheck.json').write_text(json.dumps(out, indent=1), 'utf-8', newline='\n')
    print({k: v for k, v in out.items() if k not in ('summary', 'cells')})
    for k, v in S.items():
        print(k, 'max thr', v['largest_threshold_fp_le_5pct'])
        for t in ('0.6', '0.55', '0.5', '0.45'): print('  ', t, {a: [round(x, 3) for x in y] for a, y in v[t].items()})
