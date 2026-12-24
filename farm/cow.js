// The cow: her body (cow.bin, made by cow_body.py) on the skeleton and the walk of the farm. Walk: a slow four-beat walk, back foot into the mark of the front foot.
import { Animal } from './core/quadruped.js'; import { loadBody } from './gl.js';
const A = 1.02, O = [.945,1.385], H = (a, b, z = 0) => [O[0] + a*Math.cos(A) + b*Math.sin(A), O[1] - a*Math.sin(A) + b*Math.cos(A), z];
const down = { back: { foot: [-.02,.05,.30], cannon: 1.45, toe: 1.3 }, front: { foot: [.20,.05,.17], cannon: -1.5, toe: -1.4 } };
export const rig = { joints: { root: [-.45,1.1,0], chest: [.05,1.1,0], neck: [.50,1.10,0], neck2: [.73,1.22,0], head: [.925,1.345,0], jaw: H(.17,-.10), earR: H(.030,-.040,.085), earL: H(.030,-.040,-.085), tail1: [-.80,1.215,0], tail2: [-.905,.98,0], tail3: [-.92,.70,0],
    back: [[-.54,1.05,.12],[-.385,.775,.160],[-.665,.50,.160],[-.603,.125,.160],[-.56,0,.160]], front: [[.45,1.0,.10],[.285,.725,.145],[.40,.41,.14],[.409,.125,.14],[.452,0,.14]] },
  walk: { stride: 1.60, seconds: 1.40, onGround: .65, lift: .10, order: [0,.25,.5,.75] }, bob: .008, sway: .014, nod: .055, roll: .02, shoulder: .3, fold: { front: .8, back: .12 },
  mood: { eat: { pitch: -.10, neck: -1.18, neck2: -.45, head: 1.30, jaw: .1 }, look: { neck: .22, neck2: .08, head: .06, ears: -.2 }, drink: { pitch: -.08, neck: -1.1, neck2: -.25, head: 1.1, jaw: .03 },
    lie: { drop: .6, roll: .08, neck: .15, head: .05, jaw: .06, tail: .12, tail2: .38, tail3: .68, ...down }, sleep: { drop: .6, roll: .08, neck: -.45, neck2: -.25, head: 1.08, headYaw: .25, ears: .3, tail: .12, tail2: .38, tail3: .68, ...down } } };
export const kind = { create: o => new Animal({ name: 'cow', size: 1.15, rig }, o) };
export const cow = async (gl, file = 'cow') => ({ body: await loadBody(gl, file), create: kind.create });
