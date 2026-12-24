// Small math for 3x4 matrices (row order: r00 r01 r02 tx, r10 r11 r12 ty, r20 r21 r22 tz).
export const I = () => [1,0,0,0, 0,1,0,0, 0,0,1,0];
export const mul = (a, b) => { const o = new Array(12); for (let r = 0; r < 3; r++) for (let c = 0; c < 4; c++) o[r*4+c] = a[r*4]*b[c] + a[r*4+1]*b[4+c] + a[r*4+2]*b[8+c] + (c === 3 ? a[r*4+3] : 0); return o; };
export const move = (x, y, z) => [1,0,0,x, 0,1,0,y, 0,0,1,z];
export const size = (s, sy = s, sz = s) => [s,0,0,0, 0,sy,0,0, 0,0,sz,0];
export const rotX = a => { const c = Math.cos(a), s = Math.sin(a); return [1,0,0,0, 0,c,-s,0, 0,s,c,0]; };   // roll
export const rotY = a => { const c = Math.cos(a), s = Math.sin(a); return [c,0,s,0, 0,1,0,0, -s,0,c,0]; };   // + turns the head to its left
export const rotZ = a => { const c = Math.cos(a), s = Math.sin(a); return [c,-s,0,0, s,c,0,0, 0,0,1,0]; };   // + lifts the front (+X goes up)
export const chain = (...m) => m.reduce(mul);
export const at = (m, p) => [m[0]*p[0]+m[1]*p[1]+m[2]*p[2]+m[3], m[4]*p[0]+m[5]*p[1]+m[6]*p[2]+m[7], m[8]*p[0]+m[9]*p[1]+m[10]*p[2]+m[11]];
export const dirOf = (m, d) => [m[0]*d[0]+m[1]*d[1]+m[2]*d[2], m[4]*d[0]+m[5]*d[1]+m[6]*d[2], m[8]*d[0]+m[9]*d[1]+m[10]*d[2]];
export const sub = (a, b) => [a[0]-b[0], a[1]-b[1], a[2]-b[2]], add = (a, b) => [a[0]+b[0], a[1]+b[1], a[2]+b[2]], times = (a, k) => [a[0]*k, a[1]*k, a[2]*k];
export const dot = (a, b) => a[0]*b[0]+a[1]*b[1]+a[2]*b[2], cross = (a, b) => [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]];
export const len = a => Math.hypot(a[0], a[1], a[2]), unit = a => { const l = len(a) || 1; return [a[0]/l, a[1]/l, a[2]/l]; };
export const mix = (a, b, t) => a + (b - a) * t, clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), smooth = t => { t = clamp(t); return t*t*(3-2*t); };
// the smallest turn that brings direction a to direction b
export const between = (a, b) => { a = unit(a); b = unit(b); const v = cross(a, b), c = dot(a, b); if (c < -.9999) return rotX(Math.PI); const k = 1/(1+c), [x, y, z] = v;
  return [x*x*k+c, x*y*k-z, x*z*k+y, 0, y*x*k+z, y*y*k+c, y*z*k-x, 0, z*x*k-y, z*y*k+x, z*z*k+c, 0]; };
export const random = (seed = 7) => { let s = seed % 2147483647 || 7; return () => (s = s*16807 % 2147483647) / 2147483647; };
// place something on the land: heading 0 looks to the right of the page, + turns it toward the viewer
export const place = (x, z, heading = 0, scale = 1, y = 0) => { const c = Math.cos(heading)*scale, s = Math.sin(heading)*scale; return [c,0,-s,x, 0,scale,0,y, s,0,c,z]; };
