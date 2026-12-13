import { expect, test } from "@playwright/test";

const pdf = { name: "private.pdf", mimeType: "application/pdf", buffer: Buffer.from("test-only") };
const endpoint = "http://127.0.0.1:8000/api/v1/resumes/match";
const headers = { "Access-Control-Allow-Origin": "http://127.0.0.1:3100" };
const job = {
  title: "Python Intern",
  company: "Test",
  location: "Delhi",
  source: "Lever",
  skills: ["Python", "SQL"],
  url: "https://jobs.lever.co/test/123",
  early_career: true,
};
const json = {
  skills: ["Python"],
  unavailable: ["Example"],
  scanned: 3,
  pages_without_text: [2],
  checked_at: "2026-12-01T00:00:00Z",
  jobs: [job, { ...job, title: "Developer", early_career: false, url: job.url + "4" }],
};

for (const width of [320, 1440]) {
  test("local search, privacy, filtering and bookmarks at " + width, async ({ page }) => {
    await page.setViewportSize({ width, height: 850 });
    let posts = 0;
    await page.route(endpoint, (route) => {
      posts++;
      expect(route.request().postData()).not.toContain(pdf.name);
      expect(route.request().postData()).toContain("test-only");
      return route.fulfill({ headers, json });
    });
    await page.goto("/");
    await page.locator("input[type=file]").setInputFiles(pdf);
    expect(posts).toBe(0);
    await page.getByText("Find real jobs").click();
    await page.getByText("Skip animation").click();
    await expect(page.locator(".job")).toHaveCount(2);
    expect(posts).toBe(1);
    await expect(page.getByText(/Unavailable during/)).toBeVisible();
    await expect(page.getByText(/No readable text/)).toBeVisible();
    await page.getByRole("checkbox").check();
    await expect(page.locator(".job")).toHaveCount(1);
    await page.getByRole("searchbox").fill("Mumbai");
    await expect(page.locator(".job")).toHaveCount(0);
    await page.getByRole("searchbox").clear();
    await page.getByRole("checkbox").uncheck();
    await page.getByRole("button", { name: "Save Python Intern" }).click();
    await page.getByRole("button", { name: /^Saved/ }).click();
    await expect(page.locator(".job")).toHaveCount(1);
    await expect(page.getByRole("link")).toHaveAttribute("href", job.url);
    await page.getByText("Other terms in this listing").click();
    await expect(page.getByText("SQL")).toBeVisible();
    expect(
      await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth),
    ).toBeLessThanOrEqual(0);
    await page.getByText("Change resume").click();
    await expect(page.getByText("Upload resume")).toBeVisible();
  });
}

test("an unreadable PDF does not show demo matches", async ({ page }) => {
  await page.route(endpoint, (route) =>
    route.fulfill({ headers, status: 422, json: { message: "PDF has no text" } }),
  );
  await page.goto("/");
  await page.locator("input[type=file]").setInputFiles(pdf);
  await page.getByText("Find real jobs").click();
  await expect(page.getByText("PDF has no text")).toBeVisible();
  await expect(page.locator(".job")).toHaveCount(0);
  await page.getByText("Replace file").click();
  await expect(page.getByText("Upload resume")).toBeVisible();
});
