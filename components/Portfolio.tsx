"use client";

import { useState } from "react";
import { motion, AnimatePresence } from "framer-motion";
import Reveal from "@/components/motion/Reveal";

type CaseStudy = {
  title: string;
  problem: string;
  approach: string;
  result: string;
  tags: string[];
  span?: string;
};

const caseStudies: CaseStudy[] = [
  {
    title: "GenAI Energy Assistant",
    span: "md:col-span-2",
    problem:
      "Utility customers ask free-form questions about usage and billing; support teams needed grounded, real-time answers without building a separate bot per use case.",
    approach:
      "Built the Python/FastAPI backend for a supervisor-led multi-agent assistant (four specialists with an optional 3-step planner) behind edge jailbreak/prompt-injection guardrails, deterministic billing/pricing tools, and an in-memory rate-plan embedding index. Chat-start prewarming and two-tier Redis/pod-memory caching (1–7ms warm projections, circuit-breaker fallback) cut redundant API hops; deployed on sticky-session autoscaled AWS EKS with per-utility config overlays and no code forks.",
    result:
      "Cut mean answer latency 26% (11.7s to 8.7s), data-API calls per turn 85% (5.37 to 0.82), and LLM cost 13% while lifting quality from 90.6% to 97.1% (0 error answers) across a 3,825-turn production eval, gated via LangSmith traces and multi-evaluator regression suites.",
    tags: ["Python", "FastAPI", "LangGraph", "Redis", "AWS EKS"],
  },
  {
    title: "Home Energy Report (HER)",
    problem:
      "Utility partners needed millions of personalized paper energy reports assembled and mailed every year, from 30+ interchangeable sections, without the pipeline falling behind during peak billing cycles.",
    approach:
      "Built the backend APIs and Cassandra/MySQL persistence layer (month-bounded partition keys, prepared statements, batch ops) in Java/Spring Boot, plus the PDF generation microservice — headless Chrome via CDP4J driven by AWS SQS workers with priority/normal queues and queue-age/DLQ alerting. Report generation is multi-threaded with ExecutorService/CompletableFuture and per-user Redis distributed locking, with form population via Apache PDFBox before S3 persistence. Led a 3-engineer pod with end-to-end ownership across HLD/LLD, JUnit 5/Mockito reviews, mentoring, and incident RCAs.",
    result:
      "Delivers 6M+ paper reports a year across multi-tenant utility partners. QR codes generated via AWS Lambda link each paper report back to a digital session, streaming scan events through Kinesis Firehose into S3 and Redshift.",
    tags: ["Java", "Spring Boot", "Cassandra", "AWS SQS", "Redis"],
  },
  {
    title: "Email Notification System",
    problem:
      "The same energy-insight content going into paper reports also needed to reach customers by email at much higher cadence and volume, across four regions with different formatting needs (NA, EU, Canada, Japan).",
    approach:
      "Designed and built a scalable, event-driven email microservice in Java/Spring Boot with a plugin-based section-composition engine — 15+ injectable content providers that compose per campaign without duplicating pipeline code. Delivery runs on queue-backed bounded AWS SQS workers with Velocity templates, configurable SparkPost/SMTP providers, and exponential backoff retries (3x, 500ms initial, 4x multiplier), plus structured log/export streams via Kafka. Jenkins CI/CD automates testing and deployment, with Prometheus/Grafana and CloudWatch alerting on latency, failures, and delivery health.",
    result:
      "Delivers 20M+ emails a year with visibility into failures before they become customer-facing incidents.",
    tags: ["Java", "Spring Boot", "Kafka", "AWS SQS"],
  },
  {
    title: "Utility Web Dashboard",
    problem:
      "A white-labeled customer dashboard needed to show usage across electric, gas, water, and solar net-metering for 300K+ active customers — fast, securely, and across multiple utility brands on shared infrastructure.",
    approach:
      "Built layered Spring Boot services and time-series aggregation REST APIs supporting multiple fuel types with configurable granularity. Secured the APIs with OAuth 2.0 (client_credentials and refresh_token grant types), JDBC-backed token persistence, and role-based access control.",
    result:
      "Optimized response times on high-traffic endpoints using Redis master-replica caching, in-memory TTL caching, selective data loading, and GZIP compression.",
    tags: ["Java", "Spring Boot", "OAuth 2.0", "Redis"],
  },
];

function CaseStudyCard({ cs, delay }: { cs: CaseStudy; delay: number }) {
  const [open, setOpen] = useState(false);

  return (
    <Reveal delay={delay} className={cs.span}>
      <div
        className={`h-full rounded-lg border p-6 flex flex-col gap-3 transition-colors ${
          open
            ? "border-accent/50 bg-white/[0.04]"
            : "border-white/10 bg-white/[0.02] hover:border-white/20 hover:bg-white/[0.04]"
        }`}
      >
        <button
          type="button"
          onClick={() => setOpen((v) => !v)}
          className="text-left flex items-start justify-between gap-4"
        >
          <span className="text-lg font-medium">{cs.title}</span>
          <span className="font-mono text-xs text-accent shrink-0 mt-1">
            {open ? "[−]" : "[+]"}
          </span>
        </button>

        <p className="text-sm text-muted leading-relaxed">
          <span className="text-body font-medium">Problem: </span>
          {cs.problem}
        </p>

        <AnimatePresence initial={false}>
          {open && (
            <motion.div
              initial={{ height: 0, opacity: 0 }}
              animate={{ height: "auto", opacity: 1 }}
              exit={{ height: 0, opacity: 0 }}
              transition={{ duration: 0.3, ease: "easeInOut" }}
              className="overflow-hidden"
            >
              <div className="space-y-3 text-sm text-muted leading-relaxed pt-1">
                <p>
                  <span className="text-body font-medium">Approach: </span>
                  {cs.approach}
                </p>
                <p>
                  <span className="text-body font-medium">Result: </span>
                  {cs.result}
                </p>
              </div>
            </motion.div>
          )}
        </AnimatePresence>

        <div className="mt-auto flex flex-wrap gap-2 pt-2">
          {cs.tags.map((tag) => (
            <span
              key={tag}
              className="font-mono text-xs rounded-full border border-white/15 px-3 py-1 text-muted"
            >
              {tag}
            </span>
          ))}
        </div>
      </div>
    </Reveal>
  );
}

export default function Portfolio() {
  return (
    <section id="work" className="max-w-content mx-auto px-6 py-28">
      <Reveal>
        <h2 className="text-3xl md:text-4xl font-semibold mb-2">
          My Portfolio
        </h2>
        <p className="font-mono text-xs text-muted mb-12">
          # click a card to expand approach + result
        </p>
      </Reveal>

      <div className="grid md:grid-cols-2 gap-6">
        {caseStudies.map((cs, i) => (
          <CaseStudyCard key={cs.title} cs={cs} delay={i * 0.06} />
        ))}
      </div>
    </section>
  );
}
