'use client';
import { useEffect, useLayoutEffect, useRef, useState } from 'react';

type Farm = { resting: boolean; rest(v: boolean): void; end(): void; relayout(): Promise<unknown> };
type Module = { startFarm(root: HTMLElement, o: { canvas: HTMLCanvasElement; time: Day; still: boolean; onRest(): void }): Promise<Farm> };
const DAYS = ['morning', 'noon', 'evening', 'night'] as const;
type Day = (typeof DAYS)[number];
const label = (d: Day) => d[0].toUpperCase() + d.slice(1);

// The same choice as in the first script of FarmHome. It also runs when the visitor comes from another page of the site.
const dayNow = (): Day => {
  const asked = new URLSearchParams(location.search).get('day') as Day, h = new Date().getHours();
  return DAYS.includes(asked) ? asked : h >= 5 && h < 11 ? 'morning' : h >= 11 && h < 16 ? 'noon' : h >= 16 && h < 19 ? 'evening' : 'night';
};
const useBeforePaint = typeof window === 'undefined' ? useEffect : useLayoutEffect;

// Draws the farm behind the text, and shows the buttons for the time of day and for rest.
export default function FarmLife({ base, label: words }: { base: string; label: string }) {
  const here = useRef<HTMLDivElement>(null), farm = useRef<Farm | null>(null), turn = useRef(0);
  const [day, setDay] = useState<Day | null>(null), [rest, setRest] = useState(false), [ready, setReady] = useState(false), [open, setOpen] = useState(false);

  useBeforePaint(() => {
    const root = here.current!.closest<HTMLElement>('.farm')!;
    root.dataset.day = dayNow();
    root.classList.remove('still');
    setDay(dayNow());
  }, []);

  useEffect(() => {
    if (!day) return;
    const root = here.current!.closest<HTMLElement>('.farm')!, mine = ++turn.current, old = root.querySelector('canvas.on');
    const canvas = document.createElement('canvas'), still = matchMedia('(prefers-reduced-motion: reduce)').matches;
    canvas.className = 'land';
    canvas.setAttribute('role', 'img');
    canvas.setAttribute('aria-label', words);
    root.prepend(canvas);
    root.dataset.day = day;
    let own: Farm | null = null, width = innerWidth, wait = 0, over = false;

    // Without WebGL, or after a fault, the page shows the saved pictures. They show the morning.
    const pictures = () => { if (over) return; canvas.remove(); old?.remove(); root.dataset.day = 'morning'; root.classList.add('still'); setReady(false); };
    const lost = () => { if (!over) pictures(); };
    canvas.addEventListener('webglcontextlost', lost);
    const resize = () => { if (innerWidth === width) return; width = innerWidth; clearTimeout(wait); wait = window.setTimeout(() => own?.relayout(), 250); };
    addEventListener('resize', resize);

    const src = `${base}/farm.js`;
    (import(/* webpackIgnore: true */ src) as Promise<Module>)
      .then((m) => { if (over) return null; return m.startFarm(root, { canvas, time: day, still, onRest: () => setRest(true) }); })
      .then((f) => {
        if (!f) return;
        if (over || mine !== turn.current) { f.end(); return; }
        own = farm.current = f;
        Object.assign(window, { farm: f }); // for the test programs in tools/farm
        old?.remove();
        setRest(f.resting);
        setReady(true);
      })
      .catch((e) => { console.error(e); pictures(); });

    return () => {
      over = true;
      clearTimeout(wait);
      removeEventListener('resize', resize);
      canvas.removeEventListener('webglcontextlost', lost);
      own?.end();
      farm.current = null;
      if (!canvas.classList.contains('on')) canvas.remove();
    };
  }, [day, base, words]);

  return (
    <div ref={here} className={open ? 'bar open' : 'bar'} role="group" aria-label="The farm" hidden={!ready}>
      {/* only on a small screen: one button opens the others, so they do not cover the text */}
      <button type="button" className="opener" aria-expanded={open} aria-label={open ? 'Close' : `${day && label(day)}: change the time of day, or rest`} onClick={() => setOpen(!open)}>{open ? '×' : day && label(day)}</button>
      {DAYS.map((d) => <button key={d} type="button" aria-pressed={d === day} onClick={() => { setDay(d); setOpen(false); }}>{label(d)}</button>)}
      <button type="button" aria-pressed={rest} onClick={() => { const f = farm.current; if (!f) return; f.rest(!f.resting); setRest(f.resting); }}>Rest</button>
    </div>
  );
}
