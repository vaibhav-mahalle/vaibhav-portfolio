// The buffalo: her body (buffalo.bin, made by buffalo_body.py) on the skeleton of the farm. Walk: slow, wide feet, a heavy roll of the body.
import { Animal } from './core/quadruped.js'; import { loadBody } from './gl.js';
const down = { back: { foot: [-.12,.08,.34], cannon: 1.35, toe: 1.2 }, front: { foot: [.42,.08,.20], cannon: -1.7, toe: -1.4 } }, tail = { tail: .10, tail2: .40, tail3: .75 };
export const rig = { joints: { root: [-.45,1.0,0], chest: [.05,1.0,0], neck: [.58,1.03,0], neck2: [.80,1.11,0], head: [1.00,1.17,0], jaw: [1.06,1.00,0], earR: [1.00,1.13,.13], earL: [1.00,1.13,-.13], tail1: [-.82,1.09,0], tail2: [-.905,.86,0], tail3: [-.915,.62,0],
    back: [[-.54,.96,.20],[-.36,.67,.22],[-.66,.42,.20],[-.62,.118,.20],[-.565,0,.20]], front: [[.45,.94,.18],[.28,.66,.21],[.41,.36,.20],[.405,.118,.20],[.455,0,.20]] },
  walk: { stride: 1.45, seconds: 1.75, onGround: .7, lift: .065, order: [0,.25,.5,.75] }, bob: .012, sway: .022, roll: .042, nod: .075, heel: .7, shoulder: .22, fold: { front: .7, back: .12 },
  mood: { eat: { pitch: -.05, neck: -1.05, neck2: -.35, head: .72, jaw: .12, ears: .1 }, look: { neck: .26, neck2: .12, head: .10, ears: -.15 }, soak: { neck: .02, neck2: .04, head: .22, ears: .12, tail: .1 },
    lie: { drop: .47, neck: .14, head: .06, jaw: .06, ...tail, ...down }, sleep: { drop: .47, neck: -.36, neck2: -.18, head: .62, ears: .25, ...tail, ...down } } };
export const kind = { create: o => new Animal({ name: 'buffalo', size: 1.12, rig }, o) };
export const buffalo = async (gl, file = 'buffalo') => ({ body: await loadBody(gl, file), create: kind.create });
