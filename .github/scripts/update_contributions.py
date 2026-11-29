"""Refresh the public contribution summary in the profile README."""

import json
import subprocess
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import urlencode

LOGIN = "akashsalan"
IST = timezone(timedelta(hours=5, minutes=30))
DAY = timedelta(days=1)
README = Path(__file__).resolve().parents[2] / "README.md"
BEGIN = "<!-- github-contributions:start -->"
END = "<!-- github-contributions:end -->"
PR_SEARCH = f"is:public is:pr author:{LOGIN}"


def graphql(query):
    payload = json.dumps({"query": query}).encode()
    response = subprocess.run(
        ["gh", "api", "graphql", "--input", "-"], input=payload,
        stdout=subprocess.PIPE, check=True,
    )
    return json.loads(response.stdout)["data"]


def calendar_days(joined, today):
    ranges = []
    for year in range(joined.year, today.year + 1):
        first = max(joined, date(year, 1, 1))
        last = min(today, date(year, 12, 31))
        ranges.append(f'''
          y{year}: contributionsCollection(
            from: "{first}T00:00:00+05:30", to: "{last}T23:59:59+05:30"
          ) {{ contributionCalendar {{ weeks {{ contributionDays {{ date contributionCount }} }} }} }}
        ''')
    data = graphql('query { user(login: "' + LOGIN + '") {' + " ".join(ranges) + '} }')
    days = {}
    for collection in data["user"].values():
        for week in collection["contributionCalendar"]["weeks"]:
            for item in week["contributionDays"]:
                day = date.fromisoformat(item["date"])
                if joined <= day <= today:
                    days[day] = item["contributionCount"]
    if len(days) != (today - joined).days + 1:
        raise ValueError("GitHub returned an incomplete contribution calendar")
    return days


def streaks(days, today):
    # Keep yesterday's streak visible while the current local day is still open.
    latest = today if days[today] else today - DAY
    current = 0
    while days.get(latest, 0):
        current += 1
        latest -= DAY
    longest = run = 0
    for day in sorted(days):
        run = run + 1 if days[day] else 0
        longest = max(longest, run)
    return current, longest


def search_link(label, query):
    params = urlencode({"q": f"{PR_SEARCH} {query}", "type": "pullrequests"})
    return f"[{label}](https://github.com/search?{params})"


def summary(today):
    filters = {"merged": "is:merged", "upstream": f"is:merged -user:{LOGIN}", "opened": "is:open"}
    searches = [
        f'{key}: search(query: "{PR_SEARCH} {value}", type: ISSUE) {{ issueCount }}'
        for key, value in filters.items() if key != "opened"
    ]
    searches.append(f'''opened: search(query: "{PR_SEARCH} is:open sort:updated-desc", type: ISSUE, first: 1) {{
        issueCount nodes {{ ... on PullRequest {{ repository {{ name }} number url }} }}
    }}''')
    data = graphql('query { user(login: "' + LOGIN + '") { createdAt } ' + " ".join(searches) + ' }')
    joined = datetime.fromisoformat(data["user"]["createdAt"]).astimezone(IST).date()
    days = calendar_days(joined, today)
    current, longest = streaks(days, today)
    recent = [count for day, count in days.items() if day >= today - 364 * DAY]
    merged, upstream, opened = (data[key]["issueCount"] for key in ("merged", "upstream", "opened"))
    merged_link = search_link(f"**{merged:,}** merged", filters["merged"])
    upstream_link = search_link(f"**{upstream:,}** merged outside my repositories", filters["upstream"])
    open_link = search_link(f"**{opened:,}** open", filters["opened"])
    for pr in data["opened"]["nodes"]:
        open_link += f" · [{pr['repository']['name']} #{pr['number']}]({pr['url']})"
    current_unit = "day" if current == 1 else "days"
    longest_unit = "day" if longest == 1 else "days"
    return "\n".join([
        "| Public pull requests | GitHub contribution calendar |",
        "| --- | --- |",
        f"| {merged_link} | **{sum(recent):,}** contributions in the last 365 days |",
        f"| {upstream_link} | **{current} {current_unit}** current streak · **{longest} {longest_unit}** longest streak |",
        f"| {open_link} | **{sum(n > 0 for n in recent)}** active days in the last 365 days |",
        "",
        f"<sub>Updated {today:%d %b %Y} (India time). Streaks count consecutive days with activity on my [public contribution calendar](https://github.com/{LOGIN}?tab=overview). Longest streak covers my account history.</sub>",
    ])


if __name__ == "__main__":
    source = README.read_text(encoding="utf-8")
    if source.count(BEGIN) != 1 or source.count(END) != 1 or source.index(BEGIN) > source.index(END):
        raise ValueError("Expected one contribution summary section in README.md")
    before = source.split(BEGIN, 1)[0]
    after = source.split(END, 1)[1]
    report = summary(datetime.now(IST).date())
    result = f"{before}{BEGIN}\n\n{report}\n\n{END}{after}"
    if result != source:
        README.write_text(result, encoding="utf-8", newline="\n")
