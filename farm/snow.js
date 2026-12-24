// Snow: her body (snow.bin, made by snow_body.py) on the skeleton and the walk of the farm.
import { Animal, BONES } from './core/quadruped.js'; import { loadBody } from './gl.js';
const T = .36, O = [.352,.690], H = (a, b, z = 0) => [O[0] + a*Math.cos(T) + b*Math.sin(T), O[1] - a*Math.sin(T) + b*Math.cos(T), z];
export const rig = { joints: { root: [-.20,.47,0], chest: [.03,.48,0], neck: [.215,.54,0], neck2: [.29,.625,0], head: H(.0,-.005), jaw: H(.11,.02), earR: H(.03,.05,.036), earL: H(.03,.05,-.036), tail1: [-.268,.522,0], tail2: [-.385,.60,0], tail3: [-.43,.69,0],
    back: [[-.20,.47,.062],[-.152,.325,.070],[-.284,.155,.07],[-.270,.045,.07],[-.25,0,.07]], front: [[.212,.45,.052],[.158,.335,.060],[.185,.15,.0565],[.18,.045,.056],[.2,0,.056]] },
  walk: { stride: .8, seconds: .78, onGround: .6, lift: .055, order: [0,.25,.5,.75] }, trot: { stride: .95, seconds: .45, onGround: .42, lift: .08, order: [0,.5,.5,0], from: 1.3 }, shoulder: .28, heel: 1, bob: .012, sway: .008, nod: .035, roll: .03, follow: .85, fold: { front: .62, back: .25 },
  mood: { alert: { neck: .12, neck2: .05, head: -.06, ears: -.15, tail: .1 }, up: { neck: .12, neck2: .15, head: .62 }, sniff: { neck: -1.75, neck2: -.25, head: 1.6, pitch: -.09, drop: .03, tail: .05 },
    sit: { pitch: .80, drop: .352, neck: -.22, neck2: -.12, head: -.42, tail: -.62, back: { foot: [.045,0,.108], cannon: 1.5, toe: 0 }, front: { foot: [.10,0,.050], cannon: 0, toe: 0 } }, lie: { drop: .3, pitch: .04, neck: .08, neck2: .02, head: -.05, tail: -1.05, back: { foot: [-.11,0,.15], cannon: 1.42, toe: 0 }, front: { foot: [.47,0,.075], cannon: 1.6, toe: 0 } },
    sleep: { drop: .318, pitch: .0, neck: -.98, neck2: -.42, head: 1.36, headRoll: .10, ears: .12, tail: -1.15, tail2: .12, back: { foot: [-.11,0,.15], cannon: 1.42, toe: 0 }, front: { foot: [.40,0,.085], cannon: 1.6, toe: 0 } } } };
export const kind = { create: o => new Animal({ name: 'snow', size: 1.5, rig }, o) };
export const snow = async (gl, file = 'snow') => ({ body: await loadBody(gl, file), create: kind.create, BONES });
