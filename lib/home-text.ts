// All words of the home page. The numbers must agree with lib/projects.ts.
export const home = {
  title: 'Hi, I’m Vaibhav. I grew up in a village and delivered milk on a motorcycle. Now I write backend software in Bangalore.',
  about: 'I work at Bidgely, mostly on Java services and an AI assistant. Before that I was at Accenture.',
  why: 'Why did you come?',
  reasons: [
    { label: 'I want to hire', href: '#work' },
    { label: 'I write code', href: '#writing' },
    { label: 'I like dogs', href: '#snow' },
  ],
  projects: [
    { slug: 'energy-assistant', line: 'An assistant that answers questions about your energy bill', fact: 'It took 11.7 seconds on average. Now it takes 8.7.' },
    { slug: 'home-energy-reports', line: 'The energy report that comes on paper', fact: 'More than 6 million a year' },
    { slug: 'email-notifications', line: 'Energy emails', fact: 'More than 20 million a year' },
    { slug: 'utility-dashboard', line: 'A dashboard for electricity, gas, water, and solar', fact: 'At Accenture, for more than 300,000 customers' },
  ],
  lab: { line: 'Who owns the lock?', fact: 'A lab: watch two workers fight for one lock', href: 'https://labss-three.vercel.app/labs/distributed-lock' },
  jobs: [
    { place: 'Bidgely', fact: 'Software Engineer 2, since November 2022' },
    { place: 'Accenture', fact: 'Software Engineer, February 2021 to May 2022' },
  ],
  milk: 'I walked to school, then I rode a ladies’ bicycle. Later I delivered milk on a motorcycle.',
  farm: 'A farm from edge to edge: Snow, a white dog with tan ears, near a big tree; a cow in a meadow; a tractor in a field; a buffalo in a pond; and a village house with a motorcycle that carries milk',
};
