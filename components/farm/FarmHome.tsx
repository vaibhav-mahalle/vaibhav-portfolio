import Link from 'next/link';
import { getAllPosts } from '@/lib/posts';
import { home } from '@/lib/home-text';
import { sayingIndex } from '@/lib/sayings';
import farm from '@/lib/farm.generated.json';
import FarmLife from './FarmLife';
import Saying from './Saying';
import './farm.css';

// Runs before the first paint: the colors of the time of day, and no saved picture when the browser can draw.
const FIRST = `(r=>{const h=new Date().getHours(),q=new URLSearchParams(location.search).get('day');r.dataset.day=['morning','noon','evening','night'].includes(q)?q:h>=5&&h<11?'morning':h>=11&&h<16?'noon':h>=16&&h<19?'evening':'night';r.classList.remove('still')})(document.currentScript.parentElement)`;
const EARLY = ['farm', 'gl', 'bodies', 'land', 'tree', 'walker', 'style', 'farm-land', 'farm-day', 'snow', 'core/math', 'core/quadruped'];

// The text is plain HTML. farm/farm-land.js reads the places of the text (data-place, data-text) and puts the farm around it.
export default function FarmHome() {
  const [newest] = getAllPosts();
  return (
    <main className="farm still" data-day="morning" suppressHydrationWarning>
      <script dangerouslySetInnerHTML={{ __html: FIRST }} />
      {EARLY.map((f) => <link key={f} rel="modulepreload" href={`${farm.base}/${f}.js`} />)}
      <div data-place="shade">
        <header data-text>
          {/* eslint-disable-next-line @next/next/no-img-element */}
          <b><img src="/brand/buffalo.svg" alt="" width={26} height={26} />Vaibhav Mahalle</b>
          <nav aria-label="Main navigation">
            <a href="#work">Projects</a>
            <Link href="/writing" prefetch={false}>Writing</Link>
            <Link href="/videos" prefetch={false}>Videos</Link>
            <Link href="/about" prefetch={false}>About</Link>
            <a href="/resume.pdf">Resume</a>
          </nav>
        </header>
        <div data-text className="hello">
          <h1>{home.title}</h1>
          <p>{home.about}</p>
          <div className="why"><span>{home.why}</span>{home.reasons.map((r) => <a key={r.href} href={r.href}>{r.label}</a>)}</div>
        </div>
        <span id="snow" className="snow" />
      </div>
      <section data-place="meadow" id="work">
        <div data-text>
          <h2>Projects</h2>
          <ul>{home.projects.map((p) => <li key={p.slug}><Link href={`/work/${p.slug}`} prefetch={false}>{p.line}</Link><span>{p.fact}</span></li>)}</ul>
        </div>
      </section>
      <section data-place="field" id="writing">
        <div data-text>
          <h2>Writing and labs</h2>
          <ul>
            {newest && <li><Link href={`/writing/${newest.slug}`} prefetch={false}>{newest.title}</Link><span>{newest.subtitle}</span></li>}
            <li id="labs"><a href={home.lab.href}>{home.lab.line}</a><span>{home.lab.fact}</span></li>
          </ul>
        </div>
        <div data-text id="experience">
          <h2>Jobs</h2>
          <ul>{home.jobs.map((j) => <li key={j.place}><b>{j.place}</b><span>{j.fact}</span></li>)}</ul>
          <p className="more"><Link href="/about#experience" prefetch={false}>What I did there</Link></p>
        </div>
      </section>
      <section data-place="pond">
        <div data-text>
          <h2 className="small">Today’s saying</h2>
          <Saying first={sayingIndex(Date.now())} />
        </div>
      </section>
      <section data-place="yard" id="milk">
        <div data-text>
          <h2>The milk route</h2>
          <p>{home.milk} <Link className="keep" href="/about" prefetch={false}>The whole road</Link></p>
        </div>
      </section>
      <section data-place="end" id="contact">
        <div data-text>
          <p>If you want to talk about any of this, <a href="mailto:vaibhavmahalle95@gmail.com">write to me</a>.</p>
          <div className="links"><Link href="/videos" prefetch={false}>Videos</Link><a href="/resume.pdf">Resume</a><a href="https://www.linkedin.com/in/vaibhav-mahalle">LinkedIn</a><a href="https://github.com/vaibhav-mahalle">GitHub</a></div>
        </div>
      </section>
      <FarmLife base={farm.base} label={home.farm} />
    </main>
  );
}
