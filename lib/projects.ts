export type Project = {
  slug: string;
  title: string;
  summary: string;
  impact: string;
  tags: string[];
  contribution: string;
  problem: string;
  approach: string;
  result: string;
  nodes: string[];
  tone: string;
};

export const projects: Project[] = [
  {
    slug: 'energy-assistant',
    title: 'Energy, explained.',
    summary: 'A production multi-agent assistant that cut latency 26% and API calls 85% across 3,825 eval turns.',
    impact: '-26% latency · 97.1% quality',
    tags: ['Python', 'FastAPI', 'LangGraph', 'Redis', 'AWS EKS', 'LangSmith'],
    contribution: 'Backend engineering · Python, FastAPI & AWS EKS',
    problem: 'Customers need clear, accurate answers about energy use, bills, and rate plans grounded in live account data without slow or repetitive API hops.',
    approach: 'I built a supervisor-led multi-agent assistant (four specialists with an optional 3-step planner) behind edge jailbreak and prompt-injection guardrails, pairing deterministic billing and pricing APIs with an in-memory rate-plan embedding index. Chat-start prewarming and two-tier Redis/pod-memory caching (1–7ms warm projections, circuit-breaker fallback) eliminated redundant fetches, while LangSmith traces and structured TTFT/token telemetry gate releases.',
    result: 'Across a 3,825-turn production evaluation, the redesign reduced mean answer latency 26% (11.7s to 8.7s), data-API calls per turn 85% (5.37 to 0.82), and LLM cost 13%, while raising quality from 90.6% to 97.1% with zero error answers. Per-pilot config overlays enable multi-tenant rollout on sticky-session AWS EKS with no code forks.',
    nodes: ['Guardrails', 'Supervisor', 'Redis / Tools', 'Grounded answer'],
    tone: 'sage',
  },
  {
    slug: 'home-energy-reports',
    title: 'Millions of small details.',
    summary: 'An event-driven platform delivering 6M+ personalised paper reports each year.',
    impact: '6M+ reports per year',
    tags: ['Java', 'Spring Boot', 'SQS', 'Cassandra', 'MySQL', 'Redis', 'Kinesis Firehose', 'Redshift'],
    contribution: 'Led 3 engineers · Backend APIs and PDF generation',
    problem: 'Utility partners need personalised reports assembled from composable sections during peak billing cycles.',
    approach: 'I developed backend APIs and Cassandra/MySQL persistence (month-bounded partition keys, prepared statements, batch ops) for a distributed report platform with 30+ composable sections. I built a PDF service using headless Chrome via CDP4J and AWS SQS workers (priority/normal queues, queue-age and DLQ alerting). ExecutorService and CompletableFuture drive concurrent rendering, per-user Redis distributed locks prevent duplicate work, Apache PDFBox populates forms before S3 persistence, and QR scan events stream via Kinesis Firehose into Redshift.',
    result: 'The platform delivers 6M+ paper reports each year across multi-tenant utility partners. I led a 3-engineer pod with end-to-end ownership across HLD/LLD, JUnit 5/Mockito code reviews, mentoring, and production incident RCAs.',
    nodes: ['Event triggers', 'Priority SQS', 'Chrome + Redis lock', 'S3 / Redshift'],
    tone: 'peach',
  },
  {
    slug: 'email-notifications',
    title: 'The right message, at scale.',
    summary: 'A composable notification service that delivers 20M+ emails each year.',
    impact: '20M+ emails per year',
    tags: ['Java', 'Spring Boot', 'Kafka', 'SQS', 'Velocity', 'SparkPost', 'Prometheus', 'Grafana'],
    contribution: 'Designed and built · Java and Spring Boot',
    problem: 'Energy insights must reach customers across regions with different content and format needs.',
    approach: 'I designed and built an event-driven Java/Spring Boot service with a plugin-based composition engine and 15+ injectable content providers. Velocity templates compose each message, queue-backed bounded AWS SQS workers drive delivery across configurable SparkPost/SMTP providers with bounded exponential backoff retries (3x, 500ms initial, 4x multiplier), Kafka carries structured log/export streams, and Prometheus, Grafana, and CloudWatch monitor latency, errors, and delivery health.',
    result: 'The service delivers 20M+ emails each year across four regions. Utility campaigns reuse providers without duplicate pipeline code.',
    nodes: ['Kafka streams', '15+ providers', 'SQS workers', 'SparkPost / SMTP'],
    tone: 'lilac',
  },
  {
    slug: 'utility-dashboard',
    title: 'A clearer view of energy.',
    summary: 'Time-series services for a white-label utility dashboard used by 300K+ customers.',
    impact: '300K+ active customers',
    tags: ['Java', 'Spring Boot', 'OAuth 2.0', 'Redis', 'MySQL'],
    contribution: 'Backend APIs · Accenture',
    problem: 'Customers need secure access to electric, gas, water, and solar data across utility brands.',
    approach: 'I developed layered Java/Spring Boot services and time-series REST APIs with configurable granularity. OAuth 2.0 client-credentials and refresh-token flows, JDBC token storage, and role-based access control protect the APIs. Redis master-replica and in-memory TTL caches, selective data loading, and GZIP compression support high-traffic endpoints.',
    result: 'The white-label dashboard serves more than 300K active utility customers across multi-fuel and solar net-metering data.',
    nodes: ['Fuel / solar data', 'Time-series API', 'Redis replicas', 'Dashboard API'],
    tone: 'blue',
  },
];
