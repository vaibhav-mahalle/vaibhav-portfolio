import type { Metadata } from 'next';
import { Header, Footer } from '@/components/SiteShell';
import styles from './videos.module.css';

export const metadata: Metadata = {
  title: 'Videos — Vaibhav Mahalle',
  description:
    'Computer Networks, From First Principles: five animated explainers on packets, TCP, TLS, streaming protocols, and systems at scale.',
  alternates: { canonical: '/videos' },
};

type Episode = {
  n: number;
  title: string;
  question: string;
  duration: string;
  tags: string[];
};

const episodes: Episode[] = [
  {
    n: 1,
    title: 'But What Really Happens When You Load a Photo?',
    question:
      'One glass fiber carries only flashes of light across 10,000 km. How do 300,000 bytes arrive intact in 40 ms?',
    duration: '1:36',
    tags: ['Packets & MTU', 'TCP vs UDP', 'IP, Ethernet, DNS', 'JSON vs Protobuf'],
  },
  {
    n: 2,
    title: 'DNS & TCP Under the Hood',
    question:
      'How does your computer find the right machine, agree on a reliable conversation, and guess the speed of a pipe it cannot see?',
    duration: '4:07',
    tags: ['DNS hierarchy & TTL', '3-way handshake', 'Flow control (rwnd)', 'Congestion control (cwnd)', 'TIME_WAIT'],
  },
  {
    n: 3,
    title: 'TLS 1.3, Certificate Chains & mTLS',
    question:
      'Every router between you and your bank reads every byte. How do two strangers agree on a secret in public, and know who answered?',
    duration: '3:52',
    tags: ['Diffie-Hellman / ECDHE', '1-RTT handshake', 'AES-GCM', 'Certificate chain', 'mTLS & TLS termination'],
  },
  {
    n: 4,
    title: 'Breaking Request-Response',
    question:
      'HTTP was built to fetch one document at a time. How do you stream AI tokens, live chat, and peer video over it?',
    duration: '4:00',
    tags: ['HTTP/2 multiplexing', 'REST vs GraphQL vs gRPC', 'SSE & the NGINX buffering trap', 'WebSockets', 'WebRTC: NAT, STUN, TURN'],
  },
  {
    n: 5,
    title: 'Surviving Scale',
    question:
      'Light needs 56 ms to cross the Atlantic and back, and every server eventually crashes. How do global systems feel instant and survive a 3 AM outage?',
    duration: '3:55',
    tags: ['Speed of light & CDNs', 'L4 vs L7 load balancers', 'Backoff with full jitter', 'Idempotency keys', 'Circuit breakers'],
  },
];

export default function VideosPage() {
  return (
    <>
      <Header />
      <main className="writing-page page-wrap">
        <p className="eyebrow">VIDEOS</p>
        <h1>Computer Networks, From First Principles.</h1>
        <p className={styles.lede}>
          Five short animated explainers. Each one starts with a physical puzzle and builds the protocol that
          solves it, from a single packet to systems that survive a 3 AM outage. Animated in Manim, narrated in
          my own voice.
        </p>

        <ol className={styles.list}>
          {episodes.map((ep) => (
            <li key={ep.n} className={styles.episode} id={`episode-${ep.n}`}>
              <div className={styles.player}>
                <video
                  controls
                  preload="metadata"
                  playsInline
                  poster={`/videos/networks-ep${ep.n}.jpg`}
                  aria-label={`Episode ${ep.n}: ${ep.title}`}
                >
                  <source src={`/videos/networks-ep${ep.n}.mp4`} type="video/mp4" />
                  Your browser cannot play this video.{' '}
                  <a href={`/videos/networks-ep${ep.n}.mp4`}>Download the MP4</a>.
                </video>
              </div>
              <div className={styles.copy}>
                <span className="post-meta">
                  Episode {ep.n} · {ep.duration}
                </span>
                <h2>{ep.title}</h2>
                <p>{ep.question}</p>
                <ul className={styles.tags}>
                  {ep.tags.map((t) => (
                    <li key={t}>{t}</li>
                  ))}
                </ul>
              </div>
            </li>
          ))}
        </ol>
      </main>
      <Footer />
    </>
  );
}
