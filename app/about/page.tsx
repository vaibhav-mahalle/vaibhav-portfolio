import type { Metadata } from 'next';
import { Header, Footer } from '@/components/SiteShell';
import Journey from '@/components/Journey';
import Experience from '@/components/Experience';
export const metadata: Metadata = { title: 'A little further — Vaibhav Mahalle', description: 'A personal journey from village life and Marathi letters to backend engineering.', alternates: { canonical: '/about' } };
export default function AboutPage() { return <><Header /><main><Journey><div className="page-wrap"><Experience /></div></Journey></main><Footer /></>; }
