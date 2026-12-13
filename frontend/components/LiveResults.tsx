import { Bookmark, ExternalLink, Sprout } from "lucide-react";
import { useState } from "react";
import type { Matches } from "@/lib/live-client";

type Props = {
  result: Matches;
  saved: string[];
  setSaved: (next: string[]) => void;
  savedOnly: boolean;
  reset: () => void;
};

export function LiveResults({ result, saved, setSaved, savedOnly, reset }: Props) {
  const [query, setQuery] = useState("");
  const [early, setEarly] = useState(false);
  const [limit, setLimit] = useState(10);
  const jobs = result.jobs.filter(
    (job) =>
      (!savedOnly || saved.includes(job.url)) &&
      (!early || job.early_career) &&
      [job.company, job.title, job.location, ...job.skills]
        .join(" ")
        .toLowerCase()
        .includes(query.trim().toLowerCase()),
  );
  return (
    <main className="dashboard live-results">
      <div className="dash-intro">
        <div className="welcome">
          <i aria-hidden="true" />
          <div>
            <h1>{savedOnly ? "Saved jobs" : "Your job matches"}</h1>
            <p>
              {result.scanned} listings checked · {result.jobs.length} with shared skills ·{" "}
              {new Date(result.checked_at).toLocaleString()}
            </p>
          </div>
        </div>
        <button className="action" onClick={reset}>
          Change resume
        </button>
      </div>
      <div className="columns">
        <aside className="sheet inventory">
          <a className="underline" href="/alerts">Browse company directory</a>
          <h2>
            <Sprout />
            Resume skills
          </h2>
          <div className="flex flex-wrap gap-2">
            {result.skills.map((skill) => (
              <span className="tile known" key={skill}>
                {skill}
              </span>
            ))}
          </div>
          <p>These terms appeared in your PDF. A mention alone doesn’t establish proficiency.</p>
          {result.pages_without_text.length > 0 && (
            <p role="status">No readable text on pages {result.pages_without_text.join(", ")}.</p>
          )}
          <section>
            <h3>How jobs are ranked</h3>
            <p>
              More shared terms come first. Ties favor early-career titles. Check experience, location
              and eligibility on the employer’s site.
            </p>
            <p>Bookmarks last until you reset or refresh. Only you can submit an application.</p>
          </section>
        </aside>
        <section className="opportunities">
          {result.unavailable.length > 0 && (
            <p role="status" className="sheet">
              Unavailable during this search · {result.unavailable.join(", ")}
            </p>
          )}
          <div className="sheet mb-6">
            <label className="block font-bold">
              Filter matches
              <input
                type="search"
                className="block w-full border-2 rounded-md p-2 my-3 font-normal bg-white"
                placeholder="Role, company, skill or location"
                value={query}
                onChange={(e) => {
                  setQuery(e.target.value);
                  setLimit(10);
                }}
              />
            </label>
            <label>
              <input
                type="checkbox"
                checked={early}
                onChange={(e) => {
                  setEarly(e.target.checked);
                  setLimit(10);
                }}
              />{" "}
              Internship &amp; early-career titles only
            </label>
          </div>
          <h2 aria-live="polite">
            {jobs.length} {jobs.length === 1 ? "opportunity" : "opportunities"}
          </h2>
          {!jobs.length && (
            <p className="sheet">
              {!result.jobs.length
                ? "No shared skill terms on the available boards. Browse more employers in Job alerts."
                : savedOnly && !saved.length
                  ? "No bookmarks yet. Use Dashboard to save a job."
                  : "No results for these filters. Try a different keyword or clear the checkbox."}
            </p>
          )}
          {jobs.slice(0, limit).map((job) => {
            const shared = job.skills.filter((s) => result.skills.includes(s));
            const extra = job.skills.filter((s) => !result.skills.includes(s));
            const marked = saved.includes(job.url);
            return (
              <article key={job.url} className={"job " + (shared.length >= 3 ? "green" : "yellow")}>
                <div className="job-footer">
                  <span className="tier">
                    {shared.length} shared {shared.length === 1 ? "skill" : "skills"}
                  </span>
                  <small>{job.source}</small>
                  <button
                    className="icon-button"
                    aria-label={(marked ? "Unsave " : "Save ") + job.title}
                    aria-pressed={marked}
                    onClick={() =>
                      setSaved(marked ? saved.filter((url) => url !== job.url) : [...saved, job.url])
                    }
                  >
                    <Bookmark fill={marked ? "currentColor" : "none"} />
                  </button>
                </div>
                <h3>{job.title}</h3>
                <strong>
                  {job.company} · {job.location}
                </strong>
                <p>In both · {shared.join(", ")}</p>
                {!!extra.length && (
                  <details className="mb-4">
                    <summary>Other terms in this listing</summary>
                    <p>{extra.join(", ")}</p>
                    <p>These weren’t detected in your PDF. You may already know them.</p>
                  </details>
                )}
                <a className="action primary w-fit" href={job.url} target="_blank" rel="noreferrer">
                  View posting <ExternalLink size={16} />
                </a>
              </article>
            );
          })}
          {jobs.length > limit && (
            <button className="action" onClick={() => setLimit(limit + 10)}>
              Show more jobs
            </button>
          )}
        </section>
      </div>
    </main>
  );
}
