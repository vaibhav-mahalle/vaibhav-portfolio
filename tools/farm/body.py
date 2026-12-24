"""Smooth bodies from soft elements. An element is a ball, an egg (ellipsoid), a cone with round ends, or a flat ear.
Elements that touch melt into each other (k = how soft, in metres). Each element belongs to a bone of ../farm/core/quadruped.js.
Axes: the animal looks to +X, up is +Y, its right side is +Z. mirror=True makes the same element on the left side.
make(elements, ...) gives one closed surface with points, faces, bone weights, colour, shade in the folds, and hair direction."""
import numpy as np, json, base64
from scipy.spatial import cKDTree
V = lambda *a: np.array(a, np.float32)
def smin(a, b, k):
    h = np.maximum(k - np.abs(a - b), 0) / k; return np.minimum(a, b) - h * h * k * .25
def smax(a, b, k): return -smin(-a, -b, k)
class E:
    """one element. bone: 'name' or ('from', 'to') = changes along the cone. paint: (ink, tone)"""
    def __init__(s, kind, bone, k=.03, mirror=False, cut=False, frame=None, paint=None, **q): s.kind, s.bone, s.k, s.mirror, s.cut, s.frame, s.paint, s.q = kind, bone, k, mirror, cut, frame, paint, q
    def local(s, P):
        if s.frame is None: return P
        o, R = s.frame; return (P - o) @ R.T
    def dist(s, P):
        p = s.local(P); q = s.q
        if s.kind == 'egg':
            c = p - V(*q['at'])
            if 'turn' in q: a = q['turn']; c = np.stack([c[..., 0] * np.cos(a) + c[..., 1] * np.sin(a), -c[..., 0] * np.sin(a) + c[..., 1] * np.cos(a), c[..., 2]], -1)
            r = V(*q['r']); k0 = np.sqrt(((c / r) ** 2).sum(-1)); k1 = np.sqrt(((c / (r * r)) ** 2).sum(-1)); return k0 * (k0 - 1) / np.maximum(k1, 1e-6)
        if s.kind == 'cone':
            a, b, ra, rb = V(*q['a']), V(*q['b']), q['ra'], q['rb']; f = q.get('flat', 1.); z = V(1, 1, 1 / f); pa, ba = (p - a) * z, (b - a) * z; t = np.clip((pa @ ba) / (ba @ ba), 0, 1); t2 = t if 'mid' not in q else t; r = ra + (rb - ra) * t2 + q.get('mid', 0) * 4 * t * (1 - t); return (np.sqrt(((pa - t[..., None] * ba) ** 2).sum(-1)) - r) * min(1, f ** .5)
        if s.kind == 'ear':   # polygon in the plane (u, v), bent: w moves with u*u and v*v
            o, U, W_ = V(*q['at']), V(*q['u']), V(*q['v']); U = U / np.linalg.norm(U); W_ = W_ - U * (W_ @ U); W_ = W_ / np.linalg.norm(W_); N = np.cross(U, W_); c = p - o; u, v, w = c @ U, c @ W_, c @ N; w = w - q.get('bu', 0) * u * u - q.get('bv', 0) * v * v - q.get('b1', 0) * v
            G = np.array(q['shape'], np.float32); d = np.full(u.shape, 1e9, np.float32); sg = np.ones(u.shape, np.float32); n = len(G)
            for i in range(n):
                a, b = G[i], G[i - 1]; e = b - a; wx, wy = u - a[0], v - a[1]; t = np.clip((wx * e[0] + wy * e[1]) / (e @ e), 0, 1); bx, by = wx - e[0] * t, wy - e[1] * t; d = np.minimum(d, bx * bx + by * by); c1, c2, c3 = v >= a[1], v < b[1], e[0] * wy > e[1] * wx; f = (c1 & c2 & c3) | (~c1 & ~c2 & ~c3); sg = np.where(f, -sg, sg)
            r = q.get('round', .012); d2 = sg * np.sqrt(d) - r; th = q.get('thick', .004); a = np.maximum(d2, 0); b = np.maximum(np.abs(w) - th, 0); return np.sqrt(a * a + b * b) + np.minimum(np.maximum(d2, np.abs(w) - th), 0) - .002
    def along(s, P):
        if s.kind != 'cone': return np.zeros(P.shape[:-1], np.float32)
        a, b = V(*s.q['a']), V(*s.q['b']); return np.clip(((s.local(P) - a) @ (b - a)) / ((b - a) @ (b - a)), 0, 1)
FLIP = V(1, 1, -1)
def field(els, P):
    d = np.full(P.shape[:-1], 1e3, np.float32)
    for e in els:
        for m in ((0, 1) if e.mirror else (0,)):
            q = e.dist(P * FLIP if m else P); d = smax(d, -q, e.k) if e.cut else smin(d, q, e.k)
    return d
def grid_field(els, lo, hi, h):
    n = np.ceil((hi - lo) / h).astype(int); n[2] = n[2] // 2 * 2 + 1; ax = [lo[i] + h * np.arange(n[i]) for i in (0, 1)] + [h * (np.arange(n[2]) - n[2] // 2)]; D = np.full(n, 1e3, np.float32)
    for e in els:   # only the part of the grid near the element
        c = coarse_box(e); 
        for m in ((0, 1) if e.mirror else (0,)):
            l, u = c[0].copy(), c[1].copy()
            if m: l[2], u[2] = -c[1][2], -c[0][2]
            g = e.k + .03; i0 = [max(0, np.searchsorted(ax[i], l[i] - g)) for i in range(3)]; i1 = [min(n[i], np.searchsorted(ax[i], u[i] + g) + 1) for i in range(3)]; s = tuple(slice(a, b) for a, b in zip(i0, i1)); P = np.stack(np.meshgrid(*[ax[i][s[i]] for i in range(3)], indexing='ij'), -1).astype(np.float32); q = e.dist(P * FLIP if m else P); D[s] = smax(D[s], -q, e.k) if e.cut else smin(D[s], q, e.k)
    return D, V(ax[0][0], ax[1][0], ax[2][0])
def coarse_box(e):
    q = e.q
    if e.kind == 'egg': c, r = V(*q['at']), max(q['r']); pts = np.stack([c - r, c + r])
    elif e.kind == 'cone': a, b = V(*q['a']), V(*q['b']); r = max(q['ra'], q['rb']) + abs(q.get('mid', 0)); pts = np.stack([np.minimum(a, b) - r, np.maximum(a, b) + r])
    else: c = V(*q['at']); r = np.abs(np.array(q['shape'])).max() * 1.5 + .03; pts = np.stack([c - r, c + r])
    if e.frame is None: return pts
    o, R = e.frame; C = np.array([[pts[i][0], pts[j][1], pts[k][2]] for i in (0, 1) for j in (0, 1) for k in (0, 1)]) @ R + o; return np.stack([C.min(0), C.max(0)]).astype(np.float32)
def mesh(els, h=.003, faces=9000, keep=None):
    from skimage.measure import marching_cubes; import fast_simplification
    B = np.array([[(b := coarse_box(e))[0], b[1]] for e in els]); lo, hi = B[:, 0].min(0) - .02, B[:, 1].max(0) + .02
    if any(e.mirror for e in els): m = max(-lo[2], hi[2]); lo[2], hi[2] = -m, m
    D, o = grid_field(els, lo, hi, h); v, f, _, _ = marching_cubes(D, 0, spacing=(h, h, h)); v = v.astype(np.float32) + o
    if len(f) > faces: 
        for g in (2, 4, 7):   # gentle first; stronger only if the target is not reached
            if len(f) > faces * 1.05: v, f = fast_simplification.simplify(v.astype(np.float32), f.astype(np.int32), target_count=faces, agg=g)
    for _ in range(2):   # put each point back on the exact surface
        n = normal(els, v); v = v - n * field(els, v)[:, None] * .9
    return v.astype(np.float32), f.astype(np.int32)
def normal(els, P, e=.0012):
    g = np.stack([field(els, P + V(*(np.eye(3)[i] * e))) - field(els, P - V(*(np.eye(3)[i] * e))) for i in range(3)], -1); return g / (np.linalg.norm(g, axis=1, keepdims=True) + 1e-9)
def weights(els, P, bones, soft=.013):
    W = np.zeros((len(P), len(bones)), np.float32); D = []; 
    for e in els:
        if e.cut: continue
        for m in ((0, 1) if e.mirror else (0,)): Q = P * FLIP if m else P; D.append((e.dist(Q), e, m, e.along(Q)))
    low = np.min([d[0] for d in D], 0)
    for d, e, m, t in D:
        w = np.exp(-(d - low) / soft); b = e.bone if isinstance(e.bone, (tuple, list)) else (e.bone, e.bone); nm = lambda x: ('L' + x[1:] if x[0] == 'R' and x[1] in 'BF' else 'earL' if x == 'earR' else x) if m else x; W[:, bones.index(nm(b[0]))] += w * (1 - t); W[:, bones.index(nm(b[1]))] += w * t
    i = np.argsort(-W, 1)[:, :4]; w = np.take_along_axis(W, i, 1); w[w < w[:, :1] * .02] = 0; return i.astype(np.uint8), w / w.sum(1, keepdims=True)
def folds(els, P, N):   # shade in the folds: how much room is in front of the surface
    o = np.zeros(len(P)); s = 0
    for h, w in ((.01, 1), (.025, 1), (.05, .8), (.09, .5)): o += w * np.clip(field(els, P + N * h) / h, 0, 1); s += w
    return 1 - o / s
def roots(v, f, n, seed=5, weight=None):
    """hair roots in an order such that the first m roots are always spread evenly over the surface (farthest point order)"""
    R = np.random.default_rng(seed); a, b, c = v[f[:, 0]], v[f[:, 1]], v[f[:, 2]]; ar = np.linalg.norm(np.cross(b - a, c - a), axis=1); ar = ar * (weight if weight is not None else 1); M = n * 4; t = R.choice(len(f), M, p=ar / ar.sum()); u, w = R.random(M), R.random(M); s = u + w > 1; u[s], w[s] = 1 - u[s], 1 - w[s]; P = a[t] + (b - a)[t] * u[:, None] + (c - a)[t] * w[:, None]; sc = 1 / np.sqrt(weight[t]) if weight is not None else np.ones(M)
    order = []; free = np.ones(M, bool); area = ar.sum(); r = np.sqrt(area / 60)
    while len(order) < n and r > 1e-4:   # the distance becomes smaller in steps; only a few tries for each step
        cand = R.permutation(np.flatnonzero(free)); 
        if order: d, _ = cKDTree(P[order]).query(P[cand], distance_upper_bound=r * sc.max()); near = d <= r * sc[cand]; cand = cand[~near]
        cand = cand[:int(5 * area / (r * r))]
        if len(cand):
            pr = cKDTree(P[cand]).query_pairs(r * float(sc[cand].max()), output_type='ndarray')
            if len(pr): g = np.linalg.norm(P[cand[pr[:, 0]]] - P[cand[pr[:, 1]]], axis=1) < r * np.minimum(sc[cand[pr[:, 0]]], sc[cand[pr[:, 1]]]); pr = pr[g]; pr = pr[np.argsort(pr[:, 1], kind='stable')]
            ok = np.ones(len(cand), bool)
            for x, y in pr.tolist():
                if ok[x]: ok[y] = False
            q = cand[ok]; order += q.tolist(); free[q] = False
        r *= .88
    o = np.array(order[:n]); return t[o], np.c_[1 - u[o] - w[o], u[o], w[o]]
