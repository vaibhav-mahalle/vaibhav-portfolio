"""What each animal body needs, apart from its shape: put the parts together, shade the folds, draw pen lines on the skin, and save the small file for the page.
An animal file gives: skin (soft elements), parts [(elements, grid step, faces, kind)], and the functions paint, fur, flow, extra."""
import sys, json, time, gzip; from body import *
import scipy.sparse as sp
BONES = ['root','chest','neck','neck2','head','jaw','earL','earR','tail1','tail2','tail3'] + [l + str(i) for l in ('LB','LF','RB','RF') for i in range(4)]
KIND = dict(coat=0, ear=1, collar=2, nose=3, brass=4, horn=7, hoof=8, tuft=9, hide=10, rope=11)
egg = lambda bone, at, r, **q: E('egg', bone, at=at, r=r, **q); cone = lambda bone, a, b, ra, rb, **q: E('cone', bone, a=a, b=b, ra=ra, rb=rb, **q); m = dict(mirror=True)
def soft(x, a, b): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
unit = lambda D: D / (np.linalg.norm(D, axis=-1, keepdims=True) + 1e-6)
def curve(P, n):   # even points on a soft curve
    P = [np.array(p, float) for p in P]; P = [2 * P[0] - P[1]] + P + [2 * P[-1] - P[-2]]; out = []
    for i in range(1, len(P) - 2):
        for t in np.arange(n) / n: a, b, c, d = P[i - 1:i + 3]; out.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return [np.asarray(q, float).tolist() for q in out + [P[-2]]]
def rope(bones, pts, n=3, **q):   # a soft tube: pts = [x, y, z, radius]. bones: one name, or a function of 0..1
    c = curve(pts, n); L = len(c) - 1; return [cone(bones(i / L) if callable(bones) else bones, a[:3], b[:3], a[3], b[3], **q) for i, (a, b) in enumerate(zip(c, c[1:]))]
def ring(P, n=2): P = [np.array(p, float) for p in P]; k = len(P); return [tuple(.5 * (2 * P[i] + (P[(i + 1) % k] - P[i - 1]) * t + (2 * P[i - 1] - 5 * P[i] + 4 * P[(i + 1) % k] - P[(i + 2) % k]) * t * t + (3 * P[i] - P[i - 1] - 3 * P[(i + 1) % k] + P[(i + 2) % k]) * t ** 3)) for i in range(k) for t in np.arange(n) / n]
def frame(origin, tilt):   # the own axes of a head: a = poll to nose, b = out of the forehead, z = right
    R = np.array([[np.cos(tilt), -np.sin(tilt), 0], [np.sin(tilt), np.cos(tilt), 0], [0, 0, 1]], np.float32); O = V(*origin); return O, R, (lambda a, b, z=0.: (O + V(a, b, z) @ R).tolist()), (lambda P: (P - O) @ R.T)
def onskin(P, els):
    P = np.array(P, np.float32)
    for _ in range(14): P = P - normal(els, P) * field(els, P)[:, None] * .8
    return P, normal(els, P)
def hang(skin, at, n, soft=.03): wi, w = weights(skin, V(*at)[None], BONES, soft); return np.repeat(wi, n, 0), np.repeat(w, n, 0)
class Pen:
    """pen lines on the skin. Each point keeps its place on the bones"""
    def __init__(s, skin, soft=.03): s.skin, s.soft, s.lines = skin, soft, []
    def line(s, pts, ink=0, wide=1., a=.8, els=None, bones=None, lift=0., n=3, like=None):
        pts = curve(pts, n) if len(pts) > 2 else pts; e = els or s.skin; p, nn = onskin(pts, e)
        if like is not None: wi, w = hang(s.skin, like, len(p), s.soft)
        elif bones: wi = np.tile(np.array([BONES.index(b) for b in bones] + [0] * (4 - len(bones))), (len(p), 1)); w = np.tile(V(*([1 / len(bones)] * len(bones) + [0] * (4 - len(bones)))), (len(p), 1))
        else: wi, w = weights(e, p, BONES, s.soft)
        s.add(p + nn * lift, nn, wi, w, ink, wide, a)
    def add(s, p, n, wi, w, ink, wide, a, **q): r = lambda x, k: np.round(np.asarray(x, float), k).tolist(); s.lines.append(dict(p=r(p, 3), n=r(n, 1), b=np.asarray(wi).astype(int).tolist(), w=(np.asarray(w) * 255).round().astype(int).tolist(), ink=ink, wide=wide, a=a, **q))
def build(skin, parts, paint, fur, flow, res, faces, soft_=.03, smooth=4, light=None, coat='coat'):   # light(M) = 0..1, how much of the fold shade stays
    t = time.time(); out = []; v, f = mesh(skin, res, faces); n = normal(skin, v); wi, w = weights(skin, v, BONES, soft_); out.append((v, f, n, wi, w, KIND[coat])); solid = list(skin)
    for els, step, nf, kind, near in parts:   # near = elements that share the bones at the joint, 'skin' = it lies on the skin, (x, y, z) = it hangs from that point
        v, f = mesh(els, step, nf); wi, w = hang(skin, near, len(v)) if isinstance(near, tuple) else weights(skin, v, BONES, soft_) if near == 'skin' else weights(els + (near or []), v, BONES, .01); out.append((v, f, normal(els, v, step * .4), wi, w, KIND[kind])); solid += els if kind != 'rope' else []
    P, N, WI, W = [np.concatenate([o[i] for o in out]) for i in (0, 2, 3, 4)]; kind = np.concatenate([np.full(len(o[0]), o[5]) for o in out]); F, k = [], 0
    for o in out: F.append(o[1] + k); k += len(o[0])
    F = np.concatenate(F); full = np.zeros((len(P), len(BONES)), np.float32); np.put_along_axis(full, WI.astype(int), W.astype(np.float32), 1)
    o = np.zeros(len(P)); sw = 0
    for h, q in ((.02, 1), (.05, 1), (.10, .8), (.18, .5)): o += q * np.clip(field(solid, P + N * h) / h, 0, 1); sw += q
    ao = 1 - o / sw; e = np.r_[F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]]; A = sp.coo_matrix((np.ones(len(e) * 2), (np.r_[e[:, 0], e[:, 1]], np.r_[e[:, 1], e[:, 0]])), shape=(len(P), len(P))).tocsr(); A.data[:] = 1; dg = np.asarray(A.sum(1)).ravel()
    for _ in range(smooth): ao = .4 * ao + .6 * (A @ ao) / np.maximum(dg, 1)
    c0 = np.cumsum([0] + [len(o[0]) for o in out]); el = [i for i, q in enumerate(parts) if q[0][0].kind == 'ear']; M = dict(P=P, F=F, N=N, WI=WI, W=W, kind=kind, full=full, ear=np.concatenate([np.arange(c0[i + 1], c0[i + 2]) for i in el]) if el else np.array([], int)); ao[kind == KIND['brass']] *= .3; ao[kind == KIND['horn']] *= .5; M['ao'] = ao * light(M) if light else ao; M['tan'] = np.clip(paint(M), 0, 1); M['fur'] = np.clip(fur(M), 0, 1); D = flow(M); D = D - N * (D * N).sum(1, keepdims=True); M['flow'] = unit(D); a, b, c = P[F[:, 0]], P[F[:, 1]], P[F[:, 2]]
    if (np.cross(b - a, c - a) * N[F[:, 0]]).sum() < 0: M['F'] = F[:, [0, 2, 1]]
    print('body', len(P), 'points', len(F), 'faces', round(time.time() - t, 1), 's'); return M
def save(M, name, extra, **info):   # points in 16 bits, each list as steps from the last value, so that gzip can do its work. scale = steps for each metre
    M = {k: M[k] for k in ('P', 'F', 'N', 'WI', 'W', 'kind', 'ao', 'tan', 'fur', 'flow')}; c = M['P'][M['F']].mean(1); q = ((c - c.min(0)) / .09).astype(int); o = np.lexsort((q[:, 2], q[:, 1], q[:, 0], M['kind'][M['F'][:, 0]])); f = M['F'][o]; _, first = np.unique(f.ravel(), return_index=True); new = np.full(len(M['P']), -1); used = f.ravel()[np.sort(first)]; new[used] = np.arange(len(used)); M = {k: (new[f] if k == 'F' else v[used]) for k, v in M.items()}
    scale = int(32000 / np.abs(M['P']).max()); blob = dict(pack=1, step=10, scale=scale, **info); parts = []; off = 0
    for k, a in dict(p=(M['P'] * scale).round().astype(np.int16), n=(M['N'] * 127).round().astype(np.int8), flow=(M['flow'] * 127).round().astype(np.int8), b=M['WI'].astype(np.uint8), w=(M['W'] * 255).round().astype(np.uint8), c=np.c_[M['kind'] * 10, M['tan'] * 255, M['ao'] * 255, M['fur'] * 255].round().astype(np.uint8), f=M['F'].astype(np.uint16)).items():
        n, d = len(a), str(a.dtype); a = np.ascontiguousarray(np.diff(a.reshape(n, -1).T, axis=1, prepend=0).astype(a.dtype)); b = np.ascontiguousarray(a.view(np.uint8).reshape(-1, a.dtype.itemsize).T).tobytes(); b += b'\0' * (-len(b) % 4); blob[k] = [off, n, d]; parts.append(b); off += len(b)
    blob['extra'] = extra; raw = b''.join(parts); js = json.dumps(blob, separators=(',', ':')); open(f'{name}.bin', 'wb').write(raw); open(f'{name}.json', 'w').write(js); print(name, len(gzip.compress(raw, 9)) // 1024, '+', len(gzip.compress(js.encode(), 9)) // 1024, 'KB compressed')
