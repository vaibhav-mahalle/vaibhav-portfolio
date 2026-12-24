export default function Experience() {
  return (
    <section id="experience" className="experience" aria-labelledby="experience-heading">
      <div className="experience-intro">
        <p className="eyebrow">EXPERIENCE</p>
        <h2 id="experience-heading">Systems at human scale.</h2>
        <p>Hands-on backend work, with leadership where the work needs it.</p>
      </div>
      <div className="experience-list">
        <article className="experience-role">
          <div className="experience-role-head">
            <h3>Software Engineer 2 · Bidgely</h3>
            <span>Nov 2022 — Present · Bangalore, India</span>
          </div>
          <p className="role-focus">Backend platforms · Production GenAI</p>
          <ul>
            <li>Led <strong>3 engineers</strong> on a distributed report platform delivering <strong>6M+ paper reports</strong> and <strong>20M+ emails</strong> each year, with end-to-end ownership from HLD/LLD to production observability.</li>
            <li>Built a multi-agent GenAI assistant on AWS EKS — cut mean latency <strong>26%</strong>, data-API calls <strong>85%</strong>, and LLM cost <strong>13%</strong> while lifting quality to <strong>97.1%</strong> across a 3,825-turn production eval.</li>
          </ul>
        </article>
        <article className="experience-role">
          <div className="experience-role-head">
            <h3>Software Engineer · Accenture</h3>
            <span>Feb 2021 — May 2022 · Pune, India</span>
          </div>
          <p className="role-focus">Multi-tenant utility dashboards</p>
          <ul>
            <li>Built time-series APIs for electric, gas, water, and solar net-metering data across a dashboard with <strong>300K+ active customers</strong>.</li>
            <li>Secured services with OAuth 2.0 role-based access and improved high-traffic reads with Redis master-replica caching.</li>
          </ul>
        </article>
        <p className="education-note"><strong>B.E. Information Technology</strong> · Sinhgad College of Engineering, Pune University · Nov 2020</p>
      </div>
    </section>
  );
}
