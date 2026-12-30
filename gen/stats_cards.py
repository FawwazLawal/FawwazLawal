"""Upstream ledger for the profile README.

Reads public data only through the GitHub GraphQL API and writes:

    README.md                     the upstream ledger between the UPSTREAM markers: public
                                  pull requests authored by LOGIN in repositories it does
                                  not own, merged and open, as plain text with links
    README.md                     the ledger's dated caption between the UPSTREAM_CAPTION
                                  markers: merged, open and closed counted
    README.md                     the dated merged count between the GLANCE markers

    GITHUB_TOKEN=... python3 gen/stats_cards.py

Runs daily in .github/workflows/stats.yml. Standard library only. If the ledger query
fails, the previous ledger is left in place; it carries its own date, so it never
claims to be fresher than it is.
"""

import datetime as dt
import json
import os
import re
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
LOGIN = os.environ.get("LOGIN", "FawwazLawal")

PR_QUERY = """
query($q: String!, $after: String) {
  search(query: $q, type: ISSUE, first: 50, after: $after) {
    pageInfo { hasNextPage endCursor }
    nodes {
      ... on PullRequest {
        title url number state merged mergedAt createdAt closedAt updatedAt
        repository { nameWithOwner }
        comments(last: 10) { nodes { body author { login } } }
      }
    }
  }
}
"""

# GitHub fails the search ("Something went wrong") when one query asks for both
# closedByPullRequestsReferences and timelineItems, so they are fetched separately.
ISSUE_QUERY = """
query($q: String!, $after: String) {
  search(query: $q, type: ISSUE, first: 50, after: $after) {
    pageInfo { hasNextPage endCursor }
    nodes {
      ... on Issue {
        title url number state stateReason createdAt closedAt updatedAt
        repository { nameWithOwner }
        closedByPullRequestsReferences(first: 5, includeClosedPrs: true) { nodes { number state merged } }
      }
    }
  }
}
"""

ISSUE_REFS_QUERY = """
query($q: String!, $after: String) {
  search(query: $q, type: ISSUE, first: 50, after: $after) {
    pageInfo { hasNextPage endCursor }
    nodes {
      ... on Issue {
        url
        timelineItems(itemTypes: [CROSS_REFERENCED_EVENT], first: 20) {
          nodes { ... on CrossReferencedEvent { source { ... on PullRequest {
            number state merged repository { nameWithOwner } } } } }
        }
      }
    }
  }
}
"""

# Practice repositories (first-contribution exercises) are not project contributions.
# Compared in lower case: GitHub reports this one under both owner spellings.
LEDGER_EXCLUDE = {"mikemajdalani1/devtreasure-contributions", "mikemajdalani/devtreasure-contributions",
                  "jonathangin52/jonathangin52"}


def practice(repo):
    return repo.lower() in LEDGER_EXCLUDE

# golang/go merges changes through Gerrit. Its bot, gopherbot, then closes the pull request
# with this message (golang/build cmd/gerritbot), so GitHub reports it closed, not merged.
GERRIT_MERGED = re.compile(r"This PR is being closed because \[golang\.org/cl/\d+\]\([^)]*\) has been merged\.")


def gerrit_merged(p):
    return p["state"] == "CLOSED" and any(
        (c.get("author") or {}).get("login") == "gopherbot" and GERRIT_MERGED.search(c.get("body") or "")
        for c in (p.get("comments") or {}).get("nodes") or [])


def graphql(query, variables):
    token = os.environ["GITHUB_TOKEN"]
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": query, "variables": variables}).encode(),
        headers={"Authorization": f"bearer {token}", "Content-Type": "application/json",
                 "User-Agent": "profile-stats-cards"})
    with urllib.request.urlopen(req, timeout=30) as r:
        out = json.load(r)
    if out.get("errors"):
        raise RuntimeError(f"GraphQL errors: {out['errors']}")
    return out["data"]


def search_all(query, q):
    """Every node of a search, following the cursor past the 50-node page."""
    nodes, after = [], None
    while True:
        page = graphql(query, {"q": q, "after": after})["search"]
        nodes += [n for n in page["nodes"] if n]
        if not page["pageInfo"]["hasNextPage"]:
            return nodes
        after = page["pageInfo"]["endCursor"]


def fetch_prs():
    q = f"is:pr is:public author:{LOGIN} -user:{LOGIN} sort:created-desc"
    return search_all(PR_QUERY, q)


def fetch_issues():
    q = f"is:issue is:public author:{LOGIN} -user:{LOGIN} sort:created-desc"
    issues = search_all(ISSUE_QUERY, q)
    refs = {n["url"]: n["timelineItems"] for n in search_all(ISSUE_REFS_QUERY, q)}
    for i in issues:
        i["timelineItems"] = refs.get(i["url"], {"nodes": []})
    return issues


def pr_state(p):
    return "merged" if p.get("merged") else "closed without merging" if p["state"] == "CLOSED" else "open"


def issue_detail(i):
    parts = [f"opened {i['createdAt'][:10]}"]
    if i["state"] == "CLOSED":
        reason = (i.get("stateReason") or "").replace("_", " ").lower()
        parts.append(f"closed {i['closedAt'][:10]}" + (f" as {reason}" if reason else ""))
    else:
        parts.append("open")
    repo = i["repository"]["nameWithOwner"]
    fixes = {p["number"]: p for p in i["closedByPullRequestsReferences"]["nodes"]}
    refs = {}
    for e in i["timelineItems"]["nodes"]:
        p = (e or {}).get("source") or {}
        if p.get("number") and p["repository"]["nameWithOwner"] == repo and p["number"] not in fixes:
            refs[p["number"]] = p
    parts += [f"fix PR #{n} {pr_state(p)}" for n, p in sorted(fixes.items())]
    parts += [f"referenced by PR #{n} {pr_state(p)}" for n, p in sorted(refs.items())]
    return " · ".join(parts)


def md_escape(s):
    return re.sub(r"([\\`*_\[\]<>|])", r"\\\1", re.sub(r"\s+", " ", s or "").strip())


PAGE_SIZE = 10
MERGE_GOAL = 200


def ledger_md(prs, today, issues=()):
    """The ops log: every public pull request opened on someone else's repository, grouped
    merged / open / closed, each group sorted by its own recency (merge time, most recent
    activity, close time). Page 1 renders inline; pages 2+ sit inside <details>. Practice
    repositories are left out."""
    rows = []
    for p in prs:
        repo = p["repository"]["nameWithOwner"]
        if practice(repo):
            continue
        state = "merged" if p.get("merged") or gerrit_merged(p) else p["state"].lower()
        if state not in ("merged", "open", "closed"):
            continue
        opened = p["createdAt"][:10]
        if state == "merged":
            merged_at = p["mergedAt"] or p["closedAt"]
            when, detail = merged_at, f"opened {opened} · merged {merged_at[:10]}"
        elif state == "closed":
            when, detail = p["closedAt"] or p["createdAt"], f"opened {opened} · closed without merging"
        else:
            when, detail = p.get("updatedAt") or p["createdAt"], f"opened {opened}"
        rows.append((state, when, p, repo, detail))
    order = {"merged": 0, "open": 1, "closed": 2}
    rows.sort(key=lambda r: r[1], reverse=True)
    rows.sort(key=lambda r: order[r[0]])
    count = {k: sum(1 for r in rows if r[0] == k) for k in order}

    def row_md(r):
        state, when, p, repo, detail = r
        return (f"| `{state.upper()}` | [{md_escape(p['title'])}]({p['url']})"
                f"<br><sub>{repo} #{p['number']} · {detail}</sub> |")

    pages = [rows[i:i + PAGE_SIZE] for i in range(0, len(rows), PAGE_SIZE)] or [[]]
    out = ["| State | Pull request |", "|---|---|"]
    out += [row_md(r) for r in pages[0]]
    for pi, page in enumerate(pages[1:], start=2):
        start_n = (pi - 1) * PAGE_SIZE + 1
        end_n = start_n + len(page) - 1
        out += ["", "<details>",
                f"<summary>Page {pi} - pull requests {start_n} to {end_n}</summary>", "",
                "| State | Pull request |", "|---|---|"]
        out += [row_md(r) for r in page]
        out += ["", "</details>"]
    reported = [("reported", i.get("updatedAt") or i["createdAt"], i, i["repository"]["nameWithOwner"], issue_detail(i))
                for i in issues if not practice(i["repository"]["nameWithOwner"])]
    reported.sort(key=lambda r: r[1], reverse=True)
    if reported:
        out += ["", "| State | Issue |", "|---|---|"]
        out += [row_md(r) for r in reported]
    return "\n".join(out)


def ledger_counts(prs):
    """One count of the upstream ledger by state, practice repositories excluded."""
    count = {"merged": 0, "open": 0, "closed": 0}
    for p in prs:
        if practice(p["repository"]["nameWithOwner"]):
            continue
        state = "merged" if p.get("merged") or gerrit_merged(p) else p["state"].lower()
        if state in count:
            count[state] += 1
    return count


def ledger_caption(prs, today):
    """The GENERATED caption that follows the ledger. Separated from ledger_md so a
    hand-written block (Field notes) can sit between the tables and this caption."""
    count = ledger_counts(prs)
    return (f"<sub><code>GENERATED</code> {today} from GitHub's API by <a href=\"./gen/stats_cards.py\">gen/stats_cards.py</a>: "
            f"{count['merged']} merged · {count['open']} open · {count['closed']} closed without merging. Practice "
            f"repositories are left out. Go merges through Gerrit, so a Go pull request counts as merged when "
            f"Gerrit's bot says so. If a daily run fails, this date stops moving.</sub>")


def glance_line(prs, today):
    merged = ledger_counts(prs)["merged"]
    repos = [p["repository"]["nameWithOwner"].lower() for p in prs
             if not practice(p["repository"]["nameWithOwner"]) and (p.get("merged") or gerrit_merged(p))]
    projects = set(repos)
    repeat = sum(1 for r in projects if repos.count(r) > 1)
    goal = f"My goal is **{MERGE_GOAL}**." if merged < MERGE_GOAL else f"That reaches my goal of **{MERGE_GOAL}**."
    return (f"<code>GENERATED</code> {today} · **{merged}** pull requests merged in **{len(projects)}** projects "
            f"I don't own, more than one in **{repeat}** of them. {goal}")


def field_note_warnings(prs, readme):
    m = re.search(r"<summary><b>Field notes.*?</details>", open(readme, encoding="utf-8").read(), re.S)
    if not m:
        return []
    noted = {u.lower(): u for u in re.findall(r"\((https://github\.com/[^)\s]+/pull/\d+)\)", m.group(0))}
    merged = {p["url"].lower(): p["url"] for p in prs if not practice(p["repository"]["nameWithOwner"])
              and (p.get("merged") or gerrit_merged(p))}
    return ([f"merged pull request has no field note: {merged[u]}" for u in sorted(merged.keys() - noted.keys())]
            + [f"field note for a pull request that is not merged: {noted[u]}" for u in sorted(noted.keys() - merged.keys())])


def write_block(readme, marker, block):
    s = open(readme, encoding="utf-8").read()
    if f"<!-- {marker}:START -->" not in s:
        return False
    s = re.sub(rf"<!-- {marker}:START -->.*?<!-- {marker}:END -->",
               lambda m: f"<!-- {marker}:START -->\n{block}\n<!-- {marker}:END -->", s, flags=re.S)
    open(readme, "w", encoding="utf-8").write(s)
    return True


def main():
    readme = os.path.join(ROOT, "README.md")
    try:
        prs, issues = fetch_prs(), fetch_issues()
    except Exception as e:                      # keep the dated previous ledger rather than fail the job
        print(f"::warning title=Upstream ledger skipped::{e}")   # Actions annotation; ledger keeps its old date
        return
    today = dt.date.today().isoformat()
    wrote = write_block(readme, "UPSTREAM", ledger_md(prs, today, issues))
    write_block(readme, "UPSTREAM_CAPTION", ledger_caption(prs, today))
    glance = write_block(readme, "GLANCE", glance_line(prs, today))
    for w in field_note_warnings(prs, readme):
        print(f"::warning title=Field notes::{w}")
    print(f"::notice title=Upstream ledger::{len(prs)} pull requests found, {sum(ledger_counts(prs).values())} listed"
          f"{'' if wrote else ' (README has no UPSTREAM markers)'}"
          f"{'' if glance else ' (README has no GLANCE markers)'}")


if __name__ == "__main__":
    main()
