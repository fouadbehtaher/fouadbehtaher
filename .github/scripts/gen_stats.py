import json, os, urllib.request, datetime
U = "fouadbehtaher"
H = {"User-Agent": "stats-gen", "Accept": "application/vnd.github+json"}
if os.environ.get("GH_TOKEN"):
    H["Authorization"] = "Bearer " + os.environ["GH_TOKEN"]
def get(url):
    return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=H), timeout=30))
def count(q, kind="issues"):
    return get("https://api.github.com/search/%s?q=%s&per_page=1" % (kind, q))["total_count"]
repos, page = [], 1
while True:
    r = get("https://api.github.com/users/%s/repos?per_page=100&page=%d" % (U, page))
    repos += r
    if len(r) < 100: break
    page += 1
user = get("https://api.github.com/users/" + U)
stars = sum(x["stargazers_count"] for x in repos)
rows = [
    ("Total Stars", stars),
    ("Public Repositories", user["public_repos"]),
    ("Commits (public, all-time)", count("author:%s" % U, "commits")),
    ("Pull Requests Opened", count("author:%s+type:pr" % U)),
    ("Pull Requests Merged", count("author:%s+type:pr+is:merged" % U)),
    ("Issues Opened", count("author:%s+type:issue" % U)),
]
now = datetime.datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC")
h = 60 + 28 * len(rows) + 28
out = ['<svg xmlns="http://www.w3.org/2000/svg" width="495" height="%d" viewBox="0 0 495 %d" role="img" aria-label="GitHub stats for %s">' % (h, h, U),
 '<rect x="0.5" y="0.5" width="494" height="%d" rx="4.5" fill="#fffefe" stroke="#e4e2e2"/>' % (h - 1),
 '<text x="25" y="35" font-family="Segoe UI, Ubuntu, sans-serif" font-size="18" font-weight="600" fill="#2f80ed">Fouad Beh Taher\'s GitHub Stats</text>']
for i, (k, v) in enumerate(rows):
    y = 70 + i * 28
    out.append('<text x="25" y="%d" font-family="Segoe UI, Ubuntu, sans-serif" font-size="14" font-weight="600" fill="#434d58">%s:</text>' % (y, k))
    out.append('<text x="300" y="%d" font-family="Segoe UI, Ubuntu, sans-serif" font-size="14" font-weight="700" fill="#434d58">%s</text>' % (y, v))
out.append('<text x="25" y="%d" font-family="Segoe UI, Ubuntu, sans-serif" font-size="10" fill="#8a9099">Live from the GitHub API. Updated %s</text>' % (h - 12, now))
out.append('</svg>')
os.makedirs("stats", exist_ok=True)
open("stats/github-stats.svg", "w").write("\n".join(out))
print(rows, now)
