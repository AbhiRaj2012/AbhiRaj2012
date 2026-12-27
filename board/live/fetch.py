"""Contribution numbers from the GitHub GraphQL API. Standard library only."""
import json
import os
import urllib.request
from datetime import date, timedelta

API = "https://api.github.com/graphql"
YEARS = """query($login:String!){user(login:$login){
  repositories(ownerAffiliations:OWNER,privacy:PUBLIC){totalCount}
  contributionsCollection{contributionYears contributionCalendar{totalContributions}}}}"""
DAYS = """query($login:String!,$from:DateTime!,$to:DateTime!){user(login:$login){
  contributionsCollection(from:$from,to:$to){contributionCalendar{weeks{contributionDays{date contributionCount}}}}}}"""


def query(q, **variables):
    req = urllib.request.Request(
        API,
        json.dumps({"query": q, "variables": variables}).encode(),
        {"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}", "Content-Type": "application/json", "User-Agent": "profile-board"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        body = json.load(r)
    if body.get("errors"):
        raise SystemExit(f"GitHub API error: {body['errors']}")
    return body["data"]["user"]


def streaks(days, today):
    """(current, longest). A quiet today does not end the current streak."""
    longest = run = 0
    active = {d for d, n in days.items() if n}
    for d in sorted(active):
        run = run + 1 if d - timedelta(1) in active else 1
        longest = max(longest, run)
    d = today if today in active else today - timedelta(1)
    current = 0
    while d in active:
        current += 1
        d -= timedelta(1)
    return current, longest


def stats(login):
    user = query(YEARS, login=login)
    cc, days = user["contributionsCollection"], {}
    for year in cc["contributionYears"]:
        got = query(DAYS, login=login, **{"from": f"{year}-01-01T00:00:00Z", "to": f"{year}-12-31T23:59:59Z"})
        for week in got["contributionsCollection"]["contributionCalendar"]["weeks"]:
            for d in week["contributionDays"]:
                days[date.fromisoformat(d["date"])] = d["contributionCount"]
    current, longest = streaks(days, date.today())
    return dict(year=cc["contributionCalendar"]["totalContributions"], current=current, longest=longest, repos=user["repositories"]["totalCount"])
