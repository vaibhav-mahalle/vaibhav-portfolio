// The rules for visual continuity. Every part of the farm reads its light, its lines, and its colors from here. Change a value here, and the whole farm changes.
export const COLORS = { paper: '#fafaf7', green: '#3f7363', tan: '#d39a5b', dark: '#17382f', pink: '#c08068', grass: '#cfdcc0', soil: '#ead6b4', cool: '#9eb3b8', bark: '#a8998a', shine: '#fffaf0', metal: '#ccd9d1', steel: '#738c85', trim: '#9ec7cc', water: '#9cc0ba', deep: '#4f8583', mud: '#b89f7c' };
export const LIGHT = [-.45, .85, .35];        // from the upper left. It gives the shade on each body
export const SUN = [-.36, .90, -.12];         // the same sun for the shadows on the ground: they fall to the lower right
export const LINE = { contour: 1.45, detail: .50, hair: .34 }; // the three line widths, in px at normal page size. Each line has thin ends
export const TILT = 28;                       // how much we look down on the land, in degrees
export const PICTURES = 12;                   // drawings for each second, as in a drawn film
const vec = h => 'vec3(' + [1,3,5].map(i => (parseInt(h.slice(i, i+2), 16)/255).toFixed(4)).join(',') + ')', f = a => 'vec3(' + a.map(x => x.toFixed(4)).join(',') + ')';
export const GLSL = Object.entries({ cool: 'COOL', bark: 'BARK', shine: 'SHINE', metal: 'METAL', steel: 'STEEL', trim: 'TRIM', water: 'WATER', deep: 'DEEP', mud: 'MUD' }).map(([k, n]) => `const vec3 ${n} = ${vec(COLORS[k])};`).join('\n') + `\nconst float CONTOUR = ${LINE.contour.toFixed(3)}, DETAIL = ${LINE.detail.toFixed(3)}, HAIR = ${LINE.hair.toFixed(3)};\n#define light normalize(${f(LIGHT)})\n#define sun normalize(${f(SUN)})\n`;
// Materials. A body gives each point a kind: 0 coat, 1 ear, 2 collar, 3 nose, 4 brass, 5 leaves, 6 bark, and from 7 on the lines of this table. A new material is one new line here.
// color: normal, color2: where the body says "second color", shine 0..1, lines 0..1 (how many strokes), long: length of the strokes in metres (0 = the hair length of the body), wide: width of the strokes, straight 0..1
export const MATERIALS = { // kind 7, 8, 9 ...
  horn:   { color: '#a69a86', color2: '#2b332f', shine: .35, lines: .30, long: .07, wide: .55, straight: 1 },
  hoof:   { color: '#5b5a50', color2: '#26302c', shine: .15, lines: .35, long: .03, wide: .6, straight: 1 },
  tuft:   { color: '#4a4238', color2: '#1f2925', shine: 0, lines: 1, long: 0, wide: 1.25, straight: .4 },
  hide:   { color: '#66726f', color2: '#2c3635', shine: .10, lines: 1.15, long: 0, wide: 1.0, straight: .5 },
  rope:   { color: '#c9a56b', color2: '#8c6a3e', shine: 0, lines: .8, long: .022, wide: .8, straight: 1 },
  paint:  { color: '#b85c43', color2: '#ece4d2', shine: .55, lines: .16, long: .075, wide: .55, straight: 1 },
  enamel: { color: '#4c7d6e', color2: '#ece4d2', shine: .60, lines: .16, long: .06, wide: .5, straight: 1 },
  rubber: { color: '#6a706c', color2: '#b8a688', shine: .03, lines: .55, long: .035, wide: .6, straight: 1 },
  iron:   { color: '#56615e', color2: '#86705a', shine: .30, lines: .35, long: .045, wide: .6, straight: 1 },
  silver: { color: '#d3d5cb', color2: '#a5714a', shine: .60, lines: .22, long: .035, wide: .5, straight: 1 },
  glass:  { color: '#dfe6dc', color2: '#ffcf73', shine: .90, lines: .05, long: .02, wide: .4, straight: 1 },
  wood:   { color: '#a57b54', color2: '#5f4a38', shine: .05, lines: 1.1, long: .11, wide: .6, straight: 1 },
  tile:   { color: '#c98a66', color2: '#8c5a45', shine: 0, lines: .7, long: .05, wide: .6, straight: 1 },
  wall:   { color: '#f1e7d3', color2: '#bf9468', shine: 0, lines: .30, long: .06, wide: .55, straight: .6 },
  straw:  { color: '#dcc186', color2: '#a98a50', shine: 0, lines: 1.3, long: .12, wide: .7, straight: .7 },
  cloth:  { color: '#7fa8a2', color2: '#d39a5b', shine: 0, lines: .5, long: .04, wide: .5, straight: .8 },
};
export const KIND = Object.fromEntries(['coat','ear','collar','nose','brass','leaves','bark', ...Object.keys(MATERIALS)].map((n, i) => [n, i]));
const list = Object.values(MATERIALS), arr = (type, name, f) => `const ${type} ${name}[${list.length}] = ${type}[${list.length}](${list.map(f).join(',')});\n`;
export const MATTER = arr('vec3', 'MA', m => vec(m.color)) + arr('vec3', 'MB', m => vec(m.color2)) + arr('vec4', 'MC', m => `vec4(${[m.shine, m.lines, m.long, m.wide].map(x => x.toFixed(3)).join(',')})`) + arr('float', 'MD', m => m.straight.toFixed(3));
