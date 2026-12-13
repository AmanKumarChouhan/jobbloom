import asyncio

import httpx
import pytest

from jobbloom.providers.jobs import BOARDS
from jobbloom.services.matching import Catalog
from jobbloom.services.skills import mentions


SAMPLE = tuple(b for b in BOARDS if b.company in {"Groww", "Meesho", "Notion", "Ramp", "Replit"})


def test_term_boundaries_and_aliases():
    assert mentions("ReactJS, postgres, C++, JavaScript. GitHub; Django") == [
        "C++", "Django", "JavaScript", "PostgreSQL", "React"
    ]
    assert mentions("JavaScripted Digital reaction MySQL") == ["MySQL"]


def fake(request):
    assert request.method == "GET" and not request.content
    assert str(request.url) in {b.endpoint for b in BOARDS}
    if "greenhouse" in request.url.host:
        row = {"title": "Analyst", "location": {"name": "India"},
               "content": "&lt;b&gt;Python&lt;/b&gt; Excel",
               "absolute_url": "https://job-boards.eu.greenhouse.io/groww/jobs/1"}
        return httpx.Response(200, json={"jobs": [row, row, {"location": 3}]})
    if "lever" in request.url.host:
        return httpx.Response(200, json=[{
            "text": "Engineering Intern", "categories": {"location": "Bengaluru"},
            "lists": [{"content": "<li>Python</li>"}],
            "hostedUrl": "https://jobs.lever.co/meesho/123"
        }])
    if "ramp" in request.url.path:
        row = {"title": "Developer", "descriptionPlain": "Python SQL",
               "jobUrl": "https://jobs.ashbyhq.com/ramp/123"}
        return httpx.Response(200, json={"jobs": [
            row, dict(row, jobUrl="https://jobs.ashbyhq.com.evil.example/ramp/234"),
            dict(row, isListed=False, jobUrl="https://jobs.ashbyhq.com/ramp/456"),
        ]})
    return httpx.Response(503)


@pytest.mark.anyio
async def test_public_feed_with_partial_outage_and_unknown_dates(client, app):
    app.state.catalog = Catalog(httpx.MockTransport(fake), SAMPLE)
    response = await client.get("/api/v1/jobs/feed")
    assert response.status_code == 200
    data = response.json()
    assert len(data["jobs"]) == 3 and len(data["companies"]) == 5
    assert set(data["unavailable"]) == {"Notion", "Replit"}
    assert all(job["posted_at"] is None for job in data["jobs"])


@pytest.mark.anyio
async def test_private_matches_and_public_cache(client, app, pdf, caplog):
    calls = []

    def record(request):
        calls.append(request)
        return fake(request)

    app.state.catalog = Catalog(httpx.MockTransport(record), SAMPLE)
    endpoint = "/api/v1/resumes/match"
    response = await client.post(endpoint, files={"file": (
        "secret.pdf", pdf("secret@example.com Python SQL", None), "application/pdf")})
    assert response.status_code == 200
    assert response.headers["cache-control"] == "no-store"
    data = response.json()
    assert data["scanned"] == 3 and data["pages_without_text"] == [2]
    assert data["unavailable"] == ["Notion", "Replit"]
    assert [j["company"] for j in data["jobs"]] == ["Ramp", "Meesho", "Groww"]
    assert "secret" not in response.text + caplog.text + repr(app.state.catalog.jobs)
    second = await client.post(endpoint, files={"file": ("b.pdf", pdf("Excel"), "application/pdf")})
    assert [j["company"] for j in second.json()["jobs"]] == ["Groww"]
    assert len(calls) == len(SAMPLE)


@pytest.mark.anyio
async def test_concurrent_refresh_and_expiry():
    calls = []

    def record(request):
        calls.append(request)
        return fake(request)

    catalog = Catalog(httpx.MockTransport(record), SAMPLE)
    await asyncio.gather(catalog.refresh(), catalog.refresh())
    assert len(calls) == len(SAMPLE)
    catalog.expires = 0
    await catalog.refresh()
    assert len(calls) == len(SAMPLE) + 2


@pytest.mark.anyio
async def test_errors_do_not_fall_back_to_demo(client, app, pdf):
    app.state.catalog = Catalog(httpx.MockTransport(lambda _: httpx.Response(200, content=b"bad")), SAMPLE)
    for content, status in [(b"broken", 415), (pdf("nothing recognized"), 422), (pdf("Python"), 503)]:
        response = await client.post("/api/v1/resumes/match",
                                     files={"file": ("cv.pdf", content, "application/pdf")})
        assert response.status_code == status
        assert response.headers["cache-control"] == "no-store"
        assert "jobs" not in response.json()


@pytest.mark.anyio
async def test_only_local_browser_origins(client):
    for origin, status in [("http://127.0.0.1:3100", 200), ("https://example.com", 400)]:
        response = await client.options("/api/v1/resumes/match", headers={
            "Origin": origin, "Access-Control-Request-Method": "POST",
            "Access-Control-Request-Headers": "X-JobBloom-Local",
        })
        assert response.status_code == status

@pytest.mark.anyio
async def test_full_directory_and_expanded_feed(app, client):
    names = {"Amazon", "NVIDIA", "PhonePe", "Oracle", "Stripe"}
    def respond(request):
        host = request.url.host
        if "myworkdayjobs" in host:
            assert request.method == "POST"
            data = {"jobPostings": [{"title": "Python Engineer", "externalPath": "/job/India/Engineer_JR1",
                                     "postedOn": "Posted Today"}]}
        elif "amazon.jobs" in host:
            data = {"jobs": [{"title": "Data Engineer", "job_path": "/en/jobs/123/example"}]}
        elif "smartrecruiters" in host:
            data = {"content": [{"id": "42", "name": "Design intern"}]}
        elif "oraclecloud" in host:
            data = {"items": [{"requisitionList": [{"Id": "42", "Title": "SQL Engineer"}]}]}
        else:
            data = {"jobs": [{"id": 42, "title": "Software Engineer", "absolute_url": "https://example.org/role"}]}
        return httpx.Response(200, json=data)

    app.state.catalog = Catalog(httpx.MockTransport(respond), [b for b in BOARDS if b.company in names])
    directory = (await client.get("/api/v1/jobs/directory")).json()
    assert "TCS" in directory and len(directory["LSEG"]) == 2
    feed = (await client.get("/api/v1/jobs/feed")).json()
    assert {job["company"] for job in feed["jobs"]} == names
    assert set(feed["companies"]) == names
    assert feed["careers"] == directory and not feed["unavailable"]
    assert next(job for job in feed["jobs"] if job["company"] == "NVIDIA")["posted_at"]
