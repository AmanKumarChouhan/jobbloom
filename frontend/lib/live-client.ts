export class MatchError extends Error {}

export type LiveJob = {
  title: string;
  company: string;
  source: string;
  location: string;
  url: string;
  skills: string[];
  early_career: boolean;
};

export type Matches = {
  jobs: LiveJob[];
  skills: string[];
  scanned: number;
  unavailable: string[];
  checked_at: string;
  pages_without_text: number[];
};

export async function matchFile(file: File, signal: AbortSignal): Promise<Matches> {
  const body = new FormData();
  body.append("file", file.type ? file : file.slice(0, file.size, "application/pdf"), "resume.pdf");
  const response = await fetch("http://127.0.0.1:8000/api/v1/resumes/match", {
    method: "POST",
    body,
    signal: AbortSignal.any([signal, AbortSignal.timeout(165000)]),
    credentials: "omit",
    cache: "no-store",
    redirect: "error",
    headers: { "X-JobBloom-Local": "1" },
  });
  const result = await response.json();
  if (!response.ok) throw new MatchError(result.message || "Couldn’t match this PDF.");
  return result;
}
