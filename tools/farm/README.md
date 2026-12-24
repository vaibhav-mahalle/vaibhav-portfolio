# The farm on the home page

A drawing of a farm that runs in the browser (WebGL2, no library). The page text is plain HTML; the farm reads the places of the text and draws around it.
Run `npm run dev` and open `/?day=morning` (`noon`, `evening`, `night`).

| Change | File |
|---|---|
| Words of the page | `lib/home-text.ts`, `lib/sayings.ts` |
| Page, buttons, styles | `components/farm/` |
| Places of the road, field, pond, house, bushes | `farm/farm-land.js` |
| Light and routine for each time of day | `farm/farm-day.js` |
| Work of the tractor and the birds | `farm/farm-jobs.js` |
| Colors, line widths, materials, pictures each second | `farm/style.js` |
| Movement of an animal | `farm/snow.js`, `cow.js`, `buffalo.js`, `walker.js` |
| Tractor, motorcycle, house, straw, bird | the file with that name in `farm/` |
| Basic shapes for a new thing | `farm/shapes.js` |
| Tree, land | `farm/tree.js`, `farm/land.js` |
| How ink, wash, and hair are drawn | `farm/gl.js` |
| Body of an animal (needs `uv`) | `snow_body.py`, `cow_body.py`, `buffalo_body.py`: `./make cow_body.py`, then copy the `.bin` and `.json` to `farm/` |
| Saved pictures for a browser without WebGL | `public/farm-still/` |

`scripts/gen-farm.mjs` copies `farm/` to `public/farm/<hash>/` before each build. The hash changes with the content, so a browser can keep the files.
`./look URL OUT.png WIDTH HEIGHT WAIT JS` takes a picture. `DPR=2` = sharp, `SLOW=4` = slow processor, `CALM=1` = reduced motion, `NOJS=1 NOFARM=10` = no JavaScript.
