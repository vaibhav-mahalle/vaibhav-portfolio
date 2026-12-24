"""Snow, from soft elements. Sizes come from photos of her. Run: ./make snow_body.py"""
import sys, json, time; from body import *
B = ['root','chest','neck','neck2','head','jaw','earL','earR','tail1','tail2','tail3'] + [l + str(i) for l in ('LB','LF','RB','RF') for i in range(4)]
# ---- head: own axes a = back of the skull to the nose, b = up, z = right side
TILT, O = .36, V(.352, .690, 0); HR = np.array([[np.cos(TILT), -np.sin(TILT), 0], [np.sin(TILT), np.cos(TILT), 0], [0, 0, 1]], np.float32); HF = (O, HR)
H = lambda a, b, z=0.: (O + V(a, b, z) @ HR).tolist()
egg = lambda bone, at, r, **q: E('egg', bone, at=at, r=r, **q); cone = lambda bone, a, b, ra, rb, **q: E('cone', bone, a=a, b=b, ra=ra, rb=rb, **q); h = dict(frame=HF); m = dict(mirror=True)
toes = lambda x, z, b, s: [egg(b, (x + dx - .006, .0125, z + dz), (.0195 * s, .0135, .0092), k=.0075, **m) for dx, dz in ((.001, -.0205), (.0125, -.0074), (.0125, .0074), (.001, .0205))]
def curve(P, n):   # even points on a soft curve
    P = [np.array(p, float) for p in P]; P = [2 * P[0] - P[1]] + P + [2 * P[-1] - P[-2]]; out = []
    for i in range(1, len(P) - 2):
        for t in np.arange(n) / n: a, b, c, d = P[i - 1:i + 3]; out.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return [np.asarray(q, float).tolist() for q in out + [P[-2]]]
_t = curve([(-.325, .545, .0255), (-.390, .602, .028), (-.428, .690, .030), (-.436, .780, .027), (-.424, .850, .010)], 3)
tail = [(('tail1', 'tail2') if i < 3 else ('tail2', 'tail3') if i < 5 else 'tail3', a[0], a[1], b[0], b[1], a[2], b[2]) for i, (a, b) in enumerate(zip(_t, _t[1:]))]
skin = [
    # body: ribs, breast bone, shoulders, loin, belly, hips
    egg('chest', (.075, .452, 0), (.175, .128, .083)), egg('chest', (.185, .452, 0), (.083, .112, .070)), cone(('root', 'chest'), (-.07, .514, 0), (.165, .525, 0), .058, .056, k=.06),
    cone(('chest', 'root'), (.02, .478, 0), (-.18, .492, 0), .080, .070, k=.05), egg('root', (-.085, .435, 0), (.10, .070, .060), k=.05), egg('root', (-.205, .487, 0), (.080, .077, .066), k=.06),
    # shoulder blade and back leg muscles
    egg('chest', (.165, .475, .048), (.050, .098, .034), turn=.35, k=.035, **m), cone('RB0', (-.195, .475, .040), (-.150, .335, .064), .064, .040, k=.045, **m), cone('RB0', (-.232, .465, .040), (-.222, .30, .064), .046, .026, k=.04, **m),
    cone('RB1', (-.152, .328, .068), (-.262, .188, .070), .036, .0175, k=.028, **m), cone('RB1', (-.205, .285, .068), (-.243, .215, .070), .028, .018, k=.025, **m), cone('RB1', (-.225, .27, .069), (-.296, .168, .070), .010, .0105, k=.02, **m),
    egg('RB2', (-.284, .155, .070), (.020, .022, .0175), k=.015, **m), cone('RB2', (-.281, .150, .070), (-.270, .045, .070), .0165, .0155, k=.015, **m), cone('RB3', (-.268, .045, .070), (-.243, .020, .070), .0175, .0215, k=.02, **m), *toes(-.223, .070, 'RB3', .95),
    # front legs
    cone('RF0', (.212, .432, .046), (.160, .335, .058), .042, .034, k=.045, **m), cone('RF1', (.166, .345, .058), (.184, .165, .057), .034, .0185, k=.022, mid=.002, **m), egg('RF1', (.139, .342, .060), (.015, .017, .014), k=.02, **m),
    egg('RF2', (.185, .150, .0565), (.0205, .024, .0195), k=.015, **m), cone('RF2', (.185, .145, .0565), (.180, .048, .056), .0172, .0165, k=.015, **m), cone('RF3', (.181, .046, .056), (.204, .021, .056), .0185, .0225, k=.02, **m), *toes(.224, .056, 'RF3', 1.),
    # neck, thick as in her photos
    cone(('chest', 'neck'), (.165, .500, 0), (.262, .590, 0), .088, .070, k=.06, flat=.86), cone(('neck', 'neck2'), (.262, .590, 0), (.345, .688, 0), .069, .058, k=.04, flat=.88),
    # head: skull, forehead, cheeks, muzzle, lower jaw, lips
    egg('head', (.045, .010, 0), (.066, .053, .054), k=.03, **h), egg('head', (.084, .025, 0), (.043, .036, .041), k=.016, **h), egg('head', (.092, .031, .022), (.024, .016, .015), k=.014, **h, **m), egg('head', (.066, -.020, .030), (.046, .036, .025), k=.022, **h, **m),
    cone('head', (.105, -.004, 0), (.196, -.004, 0), .0325, .0235, k=.022, **h), cone('head', (.13, .008, 0), (.207, .0065, 0), .019, .0165, k=.016, **h), cone('head', (.055, -.046, 0), (.186, -.034, 0), .026, .0145, k=.016, **h), egg('head', (.176, -.016, .012), (.036, .0215, .0165), k=.012, **h, **m),
    egg('head', (.114, .0165, .0455), (.0165, .0115, .012), k=.012, cut=True, **h, **m),
    # tail, a thick sickle
    cone(('root', 'tail1'), (-.245, .515, 0), (-.325, .545, 0), .029, .0255, k=.03), *[cone(b, (x0, y0, 0), (x1, y1, 0), r0, r1, k=.006) for b, x0, y0, x1, y1, r0, r1 in tail]]
def ring(P, n=2): P = [np.array(p, float) for p in P]; m = len(P); return [tuple(.5 * (2 * P[i] + (P[(i + 1) % m] - P[i - 1]) * t + (2 * P[i - 1] - 5 * P[i] + 4 * P[(i + 1) % m] - P[(i + 2) % m]) * t * t + (3 * P[i] - P[i - 1] - 3 * P[(i + 1) % m] + P[(i + 2) % m]) * t ** 3)) for i in range(m) for t in np.arange(n) / n]
EAR = ring([(-.024, .002), (.006, -.006), (.034, .002), (.043, .020), (.040, .042), (.031, .064), (.020, .078), (.009, .072), (-.004, .050), (-.017, .024)])
nose = [egg('head', (.2165, .0070, 0), (.0140, .0145, .0190), k=.004, **h), egg('head', (.2100, .0115, 0), (.013, .0110, .0160), k=.006, **h), egg('head', (.2285, .0045, .0085), (.0048, .0038, .0036), k=.003, cut=True, **h, **m), egg('head', (.2310, -.0035, 0), (.004, .008, .0012), k=.002, cut=True, **h)]
ear = [E('ear', 'earR', k=.010, mirror=True, at=H(.030, .047, .034), u=(V(1., .10, .10) @ HR).tolist(), v=(V(.14, -.80, .62) @ HR).tolist(), shape=EAR, bu=5., bv=3.6, b1=-.30, thick=.0028, round=.008),
       E('egg', 'earR', at=H(.030, .044, .036), r=(.030, .012, .016), k=.016, mirror=True)]
def collar():   # a band round the neck: section by section on the skin
    c0, ax = V(.306, .640, 0), V(.62, .785, 0); ax /= np.linalg.norm(ax); s = np.cross(ax, V(0, 0, 1)); n = 40; v, f = [], []; R = []
    for i in range(n):
        g = 2 * np.pi * i / n; d = s * np.cos(g) + V(0, 0, 1) * np.sin(g); t = np.linspace(.02, .13, 200); q = field(skin, c0 + d * t[:, None].astype(np.float32)); R.append((d, t[np.argmax(q > 0)]))
    prof = [(-.0165, .001), (-.0165, .0062), (-.0128, .0074), (-.0120, .0074), (.0120, .0074), (.0128, .0074), (.0165, .0062), (.0165, .001)]
    for d, r in R: v += [c0 + ax * a + d * (r + b) for a, b in prof]
    k = len(prof)
    for i in range(n):
        for j in range(k - 1): a, b, c, e = i * k + j, i * k + j + 1, (i + 1) % n * k + j, (i + 1) % n * k + j + 1; f += [(a, c, b), (b, c, e)]
    v = V(*v); N = np.zeros_like(v); f = np.array(f); fn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]])
    if (fn * (v[f].mean(1) - c0)).sum() < 0: f = f[:, [0, 2, 1]]; fn = -fn
    for i in range(3): np.add.at(N, f[:, i], fn)
    return v, f.astype(np.int32), N / np.linalg.norm(N, axis=1, keepdims=True), c0, ax, R, np.tile([1, 1, 1, 0, 0, 1, 1, 1], n)
_c = collar(); _d, _r = _c[5][0]; BELL = _c[3] + _d * (_r + .0065) + V(.001, -.0300, 0); bell = [egg('neck', BELL.tolist(), (.0165, .0170, .0165), k=.002), egg('neck', (BELL + V(-.001, .0175, 0)).tolist(), (.0050, .0062, .0036), k=.003), egg('neck', (BELL + V(-.003, .0245, 0)).tolist(), (.0034, .0060, .0050), k=.002)]
soft = lambda x, a, b: np.clip((x - a) / (b - a), 0, 1) ** 2 * (3 - 2 * np.clip((x - a) / (b - a), 0, 1))
def paint(P):   # where her coat is cream (0 white, 1 tan). Soft, as in her photos: back, rump, tail, back of the back legs, neck, skin near the eye
    x, y, z = P.T; j = .014 * np.sin(x * 41 + 2 * np.sin(y * 33)) + .010 * np.sin(x * 23 + 1.3) + .008 * np.sin(y * 70 + x * 30)
    s = .62 * soft(y + j, .43, .575) * soft(x + (y - .52) * .9 + j, .19, -.03); s = np.maximum(s, .42 * soft(y + j, .50, .62) * soft(x, .12, .22) * soft(x, .34, .25)); tl = soft(x, -.25, -.34) * soft(y, .49, .54); s = s * (1 - tl) + tl * (.50 + .25 * soft(x + .10 * soft(y, .60, .80), -.36, -.30))
    s = np.maximum(s, .55 * soft(x + (y - .15) * .25, -.258, -.290) * soft(y, .32, .22) * soft(y, .06, .12)); s = np.maximum(s, .22 * soft(y, .30, .46) * soft(np.sin(x * 47 + 1) + np.cos(y * 39 + x * 20), -.4, 1.6))
    q = (P - O) @ HR.T; e = np.sqrt((q[:, 0] - .114) ** 2 + ((q[:, 1] - .015) * 1.25) ** 2 + (np.abs(z) - .045) ** 2); s = np.maximum(s, .62 * soft(e, .034, .010)); s = np.maximum(s, .30 * soft(q[:, 0], .10, .02) * soft(q[:, 1], .02, .06) * soft(y, .62, .68)); s = np.maximum(s, .30 * soft(q[:, 0], .188, .208) * soft(q[:, 1], -.06, -.03) * soft(y, .56, .60)); return np.clip(s, 0, 1)
def fur(P, N, W, kind):   # hair length, 0 to 1: short on the face and the feet, long at the chest, the thighs and the tail
    x, y, z = P.T; q = (P - O) @ HR.T; hd = W[:, 4:8].sum(1); tl = W[:, 8:11].sum(1); L = .25 + .08 * soft(y, .50, .38); L = np.maximum(L, .60 * soft(N[:, 0], .10, .75) * soft(y, .36, .43) * soft(x, .10, .17)); L = np.maximum(L, .42 * soft(N[:, 1], -.2, -.8) * soft(y, .30, .36))
    L = np.maximum(L, .85 * soft(N[:, 0], .10, -.65) * soft(x, -.13, -.20) * soft(y, .23, .31) * soft(y, .52, .45)); L = np.maximum(L, .75 * soft(N[:, 0], -.1, -.7) * soft(x, .10, .13) * soft(x, .19, .15) * soft(y, .22, .28) * soft(y, .42, .36)); low = soft(y, .30, .17); L = L * (1 - low) + low * (.17 - .08 * soft(y, .08, .03)); L = L * (1 - hd) + hd * (.10 + .22 * soft(q[:, 0], .13, .03)); L = L * (1 - tl) + tl * (.42 + .43 * soft(N[:, 0] * .9 - N[:, 1] * .3, .3, -.6)); L[(y < .035) & (N[:, 1] < .15)] = 0; L[kind == 1] = .16; L[kind > 1] = 0; return np.clip(L, 0, 1)
def flow(P, N, W):   # hair direction: from the nose back, along the body, down the legs, along the tail
    x, y, z = P.T; q = (P - O) @ HR.T; D = np.tile(V(-1, -.18, 0), (len(P), 1)); leg = np.clip(sum(W[:, i] for i, b in enumerate(B) if b[0] in 'LR' and b[1] in 'BF'), 0, 1)[:, None]; D = D * (1 - leg) + V(-.12, -1, 0) * leg; nk = np.clip(W[:, 2] + W[:, 3], 0, 1)[:, None]; D = D * (1 - nk) + V(-.62, -.78, 0) * nk; hd = W[:, 4:8].sum(1)[:, None]; d = np.c_[q[:, 0] - .225, q[:, 1] * 1.1 - .008, np.sign(z) * np.maximum(np.abs(z) - .004, 0) * 1.2] @ HR; d /= np.linalg.norm(d, axis=1, keepdims=True) + 1e-6; D = D * (1 - hd) + d * hd; tl = W[:, 8:11].sum(1)[:, None]; td = np.where((y < .60)[:, None], V(-.8, .55, 0), np.where((y < .72)[:, None], V(-.4, .9, 0), V(.1, 1, 0))); D = D * (1 - tl) + td * tl
    D = D - N * (D * N).sum(1, keepdims=True); return D / (np.linalg.norm(D, axis=1, keepdims=True) + 1e-6)
def build(faces=11000, res=.0026, small=1.):
    t = time.time(); out = []
    v, f = mesh(skin, res, faces); n = normal(skin, v); wi, w = weights(skin, v, B, .024); out.append((v, f, n, wi, w, 0)); print('skin', len(v), len(f), round(time.time() - t, 1), 's')
    v, f = mesh(nose, .0011, int(700 * small)); n = normal(nose, v, .0006); wi, w = weights(nose, v, B); out.append((v, f, n, wi, w, 3)); v, f = mesh(ear, .0015, int(2200 * small)); n = normal(ear, v, .0008); wi, w = weights(ear + [egg('head', (.030, .03, 0), (.03, .02, .042), k=.01, **h)], v, B, .008); out.append((v, f, n, wi, w, 1)); v, f, n, c0, ax, _, trim = collar(); q = np.clip((v - c0) @ ax / .1 + .5, 0, 1); wi = np.tile(np.array([2, 3, 0, 0], np.uint8), (len(v), 1)); w = np.c_[1 - q, q, q * 0, q * 0]; out.append((v, f, n, wi, w, 2)); v, f = mesh(bell, .0011, int(700 * small)); n = normal(bell, v, .0006); wi = np.tile(np.array([2, 3, 0, 0], np.uint8), (len(v), 1)); w = np.tile(V(.5, .5, 0, 0), (len(v), 1)); out.append((v, f, n, wi, w, 4)); allskin = skin + ear + nose
    P = np.concatenate([o[0] for o in out]); N = np.concatenate([o[2] for o in out]); WI = np.concatenate([o[3] for o in out]); W = np.concatenate([o[4] for o in out]); kind = np.concatenate([np.full(len(o[0]), o[5]) for o in out]); F, k = [], 0
    for o in out: F.append(o[1] + k); k += len(o[0])
    F = np.concatenate(F); full = np.zeros((len(P), len(B)), np.float32); np.put_along_axis(full, WI.astype(int), W.astype(np.float32), 1); ao = folds(allskin, P, N); import scipy.sparse as sp_; e_ = np.r_[F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]]; A_ = sp_.coo_matrix((np.ones(len(e_) * 2), (np.r_[e_[:, 0], e_[:, 1]], np.r_[e_[:, 1], e_[:, 0]])), shape=(len(P), len(P))).tocsr(); A_.data[:] = 1; dg = np.asarray(A_.sum(1)).ravel()
    for _ in range(4): ao = .4 * ao + .6 * (A_ @ ao) / np.maximum(dg, 1)
    ao = ao * (1 - .9 * soft(np.sqrt(((P[:, 0] + .20) / .06) ** 2 + ((P[:, 1] - .355) / .09) ** 2), 1., .5) * soft(np.abs(P[:, 2]), .055, .075)); ao[kind == 2] *= .2; ao[kind == 4] *= .3; tan = paint(P); ek = kind == 1; ev = ((P - np.array(H(.030, .047, .034)) * V(1, 1, 0)) @ HR.T)[:, 1]; tan[ek] = np.clip(.46 + .54 * soft(ev[ek], -.052, .0) - .30 * soft(ev[ek], -.058, -.074), 0, 1); tan[kind > 1] = 0; tan[kind == 2] = trim; fu = fur(P, N, full, kind)
    fl = flow(P, N, full); ek = kind == 1; ed = V(.35, -.85, .2) ; ed = ed - N[ek] * (N[ek] @ ed)[:, None]; fl[ek] = ed / (np.linalg.norm(ed, axis=1, keepdims=True) + 1e-6); a, b, c = P[F[:, 0]], P[F[:, 1]], P[F[:, 2]]
    if (np.cross(b - a, c - a) * N[F[:, 0]]).sum() < 0: F = F[:, [0, 2, 1]]
    print('all', len(P), len(F), round(time.time() - t, 1), 's'); return dict(P=P, F=F, N=N, WI=WI, W=W, kind=kind, tan=tan, ao=ao, flow=fl, fur=fu)
def onskin(P, els=None):
    P = np.array(P, np.float32); els = els or skin
    for _ in range(12): P = P - normal(els, P) * field(els, P)[:, None] * .8
    return P, normal(els, P)
def extra():   # what a careful artist adds with the pen: eyes, nostrils, mouth, whiskers, toes, nails, folds, collar rings. Each point sits on the skin and follows its bones
    r = lambda a: np.round(np.asarray(a, float), 4).tolist(); out = []; al = skin + nose
    def line(pts, ink=0, wide=1., els=None, a=.9, lift=0., wb=None):
        pts = curve(pts, 4) if len(pts) > 2 else pts
        p, n = onskin(pts, els or skin); wi, w = weights(els or skin, p, B, .024 if els is None else .008)
        if wb: wi = np.tile(np.array([B.index(b) for b in wb] + [0] * (4 - len(wb))), (len(p), 1)); w = np.tile(V(*([1 / len(wb)] * len(wb) + [0] * (4 - len(wb)))), (len(p), 1))
        out.append(dict(p=r(p + n * lift), n=r(n), b=wi.astype(int).tolist(), w=(w * 255).round().astype(int).tolist(), ink=ink, wide=wide, a=a))
    hl = lambda L: [H(*k) for k in L]
    # face
    line(hl([(.214, -.013, .004), (.205, -.0215, .012), (.190, -.0275, .017), (.172, -.0305, .021), (.154, -.0315, .025), (.138, -.0290, .030), (.128, -.0245, .034)]), 0, 1.25); line(hl([(.130, -.0255, .034), (.123, -.0215, .036), (.119, -.0140, .038)]), 3, .9, a=.7)
    line(hl([(.098, .0165, .045), (.103, .0225, .045), (.111, .0245, .045), (.119, .0215, .045), (.126, .0145, .045), (.133, .0085, .045)]), 0, 1.0); line(hl([(.088, .0300, .04), (.097, .0365, .04), (.108, .0370, .04), (.118, .0315, .04)]), 3, .9, a=.6); line(hl([(.101, .0040, .05), (.110, -.0005, .05), (.121, .0010, .05), (.130, .0060, .045)]), 2, .9, a=.6); line(hl([(.075, .062, .004), (.093, .058, .004), (.112, .045, .004), (.126, .036, .004)]), 3, .7, a=.45); line(hl([(.150, .016, .022), (.165, .014, .022), (.182, .012, .020), (.197, .010, .018)]), 3, .6, a=.35)
    nb = dict(els=al, wb=['head']); line(hl([(.2262, .0125, .0105), (.2272, .0088, .0128), (.2240, .0066, .0162), (.2195, .0075, .0186)]), 1, 3.2, **nb); line(hl([(.2310, .0060, .0004), (.2305, -.0020, .0004), (.2262, -.0100, .0004), (.2170, -.0150, .0004)]), 1, 1.2, **nb); line(hl([(.2140, .0225, .0050), (.2195, .0208, .0062), (.2240, .0175, .0068)]), 4, 1.7, a=.75, **nb)
    # whiskers: hairs that stand free
    R = np.random.default_rng(4); wh = []
    for a, b in ((.196, -.006), (.190, -.012), (.184, -.004), (.180, -.013), (.174, -.008), (.186, -.018), (.168, -.015)):
        p, n = onskin([H(a, b, .02)]); d = n[0] * .75 + V(*H(-.55, -.30 + R.uniform(-.3, .3), 0)) - V(*H(0, 0, 0)); L = R.uniform(.045, .075); t = np.linspace(0, 1, 6)[:, None]; q = p + d * t * L + V(0, -1, 0) * t * t * L * .30; out.append(dict(p=r(q), n=r(np.tile(n, (6, 1))), b=[[4, 0, 0, 0]] * 6, w=[[255, 0, 0, 0]] * 6, ink=3, wide=.75, a=.65, free=1))
    # ears: the fold at the root, a soft crease, the thick lower edge
    eo = np.array(H(.030, .047, .034)); U = V(1., .10, .10) @ HR; W_ = V(.14, -.80, .62) @ HR; U = U / np.linalg.norm(U); W_ = W_ - U * (W_ @ U); W_ = W_ / np.linalg.norm(W_); ep = lambda L: [(eo + U * u + W_ * v + V(0, 0, .010)).tolist() for u, v in L]; eb = dict(els=ear, wb=['earR'])
    line(ep([(-.018, .012), (-.002, .015), (.014, .012), (.028, .016)]), 2, 1.1, a=.38, **eb)
    # feet: the gaps between the toes, the nails
    for x, z, b in ((-.223, .070, 'RB3'), (.224, .056, 'RF3')):
        for dz in (-.0140, 0, .0140): k = .012 if dz == 0 else .006; line([(x + k - .020, .040, z + dz * .7), (x + k - .006, .031, z + dz), (x + k + .004, .019, z + dz), (x + k + .006, .007, z + dz * 1.05)], 0, .95, a=.75, wb=[b])
        for dx, dz in ((.001, -.0205), (.0125, -.0074), (.0125, .0074), (.001, .0205)): line([(x + dx + .010, .015, z + dz * 1.05), (x + dx + .017, .009, z + dz * 1.08), (x + dx + .020, .003, z + dz * 1.1)], 0, 2.0, a=.85, wb=[b])
    # body: the lines where one muscle goes over another
    for L, w, a in (([(.144, .372, .09), (.128, .350, .09), (.134, .328, .09), (.146, .312, .09)], 1.2, .6), ([(-.118, .468, .09), (-.100, .425, .09), (-.110, .378, .10), (-.132, .345, .11)], 1.1, .55), ([(-.250, .245, .10), (-.272, .205, .10), (-.281, .172, .10)], .9, .5), ([(-.262, .165, .10), (-.262, .135, .10), (-.256, .105, .10)], .8, .4), ([(.180, .180, .09), (.189, .155, .09), (.183, .130, .09)], .8, .4), ([(.300, .610, .08), (.268, .560, .09), (.232, .510, .09), (.205, .470, .09)], .9, .28), ([(.040, .470, .10), (.032, .440, .10), (.040, .410, .10)], .7, .22), ([(.000, .472, .10), (-.010, .444, .10), (-.002, .416, .10)], .7, .2)): line(L, 3, w, a=a)
    # collar: metal rings; bell: its slot and the ring that holds it
    _, _, _, c0, ax, RR, _ = collar(); rings = []
    for i in (6, 10, 14, 26 - 40, 30 - 40, 34 - 40, 18):
        if i < 0: continue
        d, rr = RR[i]; rings.append(dict(p=r(c0 + d * (rr + .0082)), n=r(d), u=r(ax), s=.0046))
    d, rr = RR[2]; rings.append(dict(p=r(c0 + d * (rr + .0086)), n=r(d), u=r(ax), s=.0125, box=1)); bb = dict(els=bell, wb=['neck', 'neck2'])
    line([(BELL + V(.04 * np.sin(t), .002, .04 * np.cos(t))).tolist() for t in np.linspace(-1.3, 1.7, 7)], 2, 1.0, a=.8, **bb); line([(BELL + V(.012, -.002, .04)).tolist(), (BELL + V(.012, -.010, .035)).tolist(), (BELL + V(.010, -.030, .02)).tolist()], 0, 1.7, **bb); line([(BELL + V(-.012, .016, .020)).tolist(), (BELL + V(-.006, .022, .020)).tolist()], 4, 2.2, a=.9, **bb)
    e, n = onskin([H(.113, .0165, .045)]); sp, sn = onskin([H(a, b, .02) for a, b in zip(R.uniform(.163, .202, 18), R.uniform(-.018, -.001, 18))]); return dict(eye=r(e[0]), eyeN=r(n[0]), eyeU=r(V(1, -.22, 0) @ HR), lines=out, rings=rings, spots=dict(p=r(sp), n=r(sn)))
def save(M, name, n_roots=26000, pack=False):
    """pack=True makes the small file for the page: points in 16 bits, each list as steps from the last value, so that gzip can do its work"""
    t = time.time()
    if pack:   # put the faces and the points in an order where neighbours come after each other
        c = M['P'][M['F']].mean(1); q = ((c - c.min(0)) / .04).astype(int); o = np.lexsort((q[:, 2], q[:, 1], q[:, 0], M['kind'][M['F'][:, 0]])); f = M['F'][o]; _, first = np.unique(f.ravel(), return_index=True); new = np.full(len(M['P']), -1); used = f.ravel()[np.sort(first)]; new[used] = np.arange(len(used)); M = {k: (new[f] if k == 'F' else v[used]) for k, v in M.items()}
    fk = M['kind'][M['F'][:, 0]]; wt = np.where(fk == 3, .4, 1.) * np.where(np.isin(fk, (2, 4)), .01, 1.); hd = np.isin(M['WI'][M['F'][:, 0], 0], [4, 6, 7]); wt = wt * np.where(hd, 2.6, 1.); ft, bc = (None, None) if pack else roots(M['P'].astype(float), M['F'], n_roots, weight=wt)   # the browser makes the hair places of the small file
    blob = {}; parts = []; off = 0
    def put(k, a):
        nonlocal off; a = np.ascontiguousarray(a); n = len(a); d = str(a.dtype)
        if pack: a = a.reshape(n, -1); a = np.diff(a.T, axis=1, prepend=0).astype(a.dtype); a = np.ascontiguousarray(a); a = np.ascontiguousarray(a.view(np.uint8).reshape(-1, a.dtype.itemsize).T)
        b = a.tobytes(); b += b'\0' * (-len(b) % 4); blob[k] = [off, n, d]; parts.append(b); off += len(b)
    put('p', (M['P'] * 36000).round().astype(np.int16) if pack else M['P'].astype(np.float32)); put('n', (M['N'] * 127).round().astype(np.int8)); put('flow', (M['flow'] * 127).round().astype(np.int8)); put('b', M['WI'].astype(np.uint8)); put('w', (M['W'] * 255).round().astype(np.uint8)); put('c', np.c_[M['kind'] * 40, M['tan'] * 255, M['ao'] * 255, M['fur'] * 255].round().astype(np.uint8)); put('f', M['F'].astype(np.uint16)); 
    if not pack: put('rt', ft.astype(np.uint16)); put('rb', (bc[:, :2] * 255).round().astype(np.uint8))
    blob['extra'] = extra(); blob['pack'] = int(pack); raw = b''.join(parts); js = json.dumps(blob, separators=(',', ':')); open(f'{name}.bin', 'wb').write(raw); open(f'{name}.json', 'w').write(js); import gzip; print(name, len(raw) // 1024, 'KB raw,', (len(gzip.compress(raw, 9)) + len(gzip.compress(js.encode(), 9))) // 1024, 'KB compressed')
if __name__ == '__main__': save(build(4400, .0036, .30), 'snow-s', 0, True) if 'small' in sys.argv else save(build(), 'snow')
