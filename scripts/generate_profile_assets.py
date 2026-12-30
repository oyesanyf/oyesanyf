#!/usr/bin/env python3
"""Generate self-hosted dynamic GitHub profile SVG cards from live GitHub API telemetry.

Queries GitHub GraphQL + REST APIs for @oyesanyf's own public non-fork repositories
and renders dark/light GitHub-themed SVG cards validated as well-formed XML:
  - metrics-dark.svg / metrics-light.svg
  - languages-dark.svg / languages-light.svg
  - activity-dark.svg / activity-light.svg
  - profile-data.json
"""

from __future__ import annotations

import argparse
import concurrent.futures
import datetime as dt
import html
import http.client
import json
import os
import pathlib
import subprocess
import sys
import xml.etree.ElementTree as ET
from typing import Any

OWNER = "oyesanyf"
API_HOST = "api.github.com"

THEMES: dict[str, dict[str, str]] = {
    "dark": {
        "bg": "#0d1117",
        "card": "#161b22",
        "border": "#30363d",
        "title": "#e6edf3",
        "text": "#c9d1d9",
        "muted": "#8b949e",
        "accent": "#58a6ff",
        "accent2": "#3fb950",
        "accent3": "#d2a8ff",
        "accent4": "#f0883e",
        "pill_bg": "#1f2937",
        "pill_border": "#374151",
        "bar_bg": "#21262d",
        "row_alt": "#131922",
    },
    "light": {
        "bg": "#ffffff",
        "card": "#f6f8fa",
        "border": "#d0d7de",
        "title": "#1f2328",
        "text": "#24292f",
        "muted": "#656d76",
        "accent": "#0969da",
        "accent2": "#1a7f37",
        "accent3": "#8250df",
        "accent4": "#bc4c00",
        "pill_bg": "#eaeef2",
        "pill_border": "#d0d7de",
        "bar_bg": "#eaeef2",
        "row_alt": "#f0f3f6",
    },
}

DEFAULT_LANG_COLOR = "#8b949e"

DARK_LANG_COLOR_OVERRIDES: dict[str, str] = {
    "YARA": "#ef4444",
    "PowerShell": "#38bdf8",
    "Lean": "#60a5fa",
    "Shell": "#3fb950",
    "Makefile": "#fbbf24",
    "Batchfile": "#a3e635",
}


def theme_lang_color(lang_name: str, raw_color: str, theme_name: str) -> str:
    if theme_name == "dark" and lang_name in DARK_LANG_COLOR_OVERRIDES:
        return DARK_LANG_COLOR_OVERRIDES[lang_name]
    return raw_color or DEFAULT_LANG_COLOR

GRAPHQL_QUERY = """
query($login: String!) {
  user(login: $login) {
    name
    login
    followers { totalCount }
    following { totalCount }
    contributionsCollection {
      contributionCalendar { totalContributions }
      totalCommitContributions
      totalPullRequestContributions
      totalPullRequestReviewContributions
      totalRepositoryContributions
    }
    repositories(
      first: 100
      ownerAffiliations: OWNER
      isFork: false
      privacy: PUBLIC
      orderBy: { field: PUSHED_AT, direction: DESC }
    ) {
      totalCount
      nodes {
        name
        description
        url
        stargazerCount
        forkCount
        pushedAt
        isArchived
        isEmpty
        primaryLanguage { name color }
        languages(first: 10, orderBy: { field: SIZE, direction: DESC }) {
          edges {
            size
            node { name color }
          }
        }
        workflows: object(expression: "HEAD:.github/workflows") {
          ... on Tree {
            entries { name }
          }
        }
        defaultBranchRef {
          name
          target {
            ... on Commit {
              history(first: 1) {
                nodes {
                  messageHeadline
                  committedDate
                }
              }
            }
          }
        }
        pullRequests(
          first: 6
          states: MERGED
          orderBy: { field: UPDATED_AT, direction: DESC }
        ) {
          nodes {
            number
            title
            mergedAt
            author { login }
          }
        }
      }
    }
  }
}
"""


def resolve_token() -> str:
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or ""
    if token.strip():
        return token.strip()
    res = subprocess.run(
        ["gh", "auth", "token"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )
    if res.returncode == 0 and res.stdout.strip():
        return res.stdout.strip()
    raise RuntimeError("No GITHUB_TOKEN / GH_TOKEN environment variable or gh CLI token available.")


def github_https_json(
    method: str,
    path: str,
    token: str,
    body: dict[str, Any] | None = None,
) -> dict[str, Any]:
    headers = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
        "User-Agent": "oyesanyf-dynamic-profile-generator/1.0",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    payload = None
    if body is not None:
        payload = json.dumps(body).encode("utf-8")
        headers["Content-Type"] = "application/json"

    conn = http.client.HTTPSConnection(API_HOST, timeout=25)
    try:
        conn.request(method, path, body=payload, headers=headers)
        resp = conn.getresponse()
        raw = resp.read().decode("utf-8", errors="replace")
        if resp.status >= 400:
            raise RuntimeError(f"GitHub API {method} {path} returned HTTP {resp.status}: {raw[:300]}")
        return json.loads(raw)
    finally:
        conn.close()


def check_branch_protected(repo_name: str, branch: str, token: str) -> bool:
    if not branch:
        return False
    try:
        data = github_https_json("GET", f"/repos/{OWNER}/{repo_name}/branches/{branch}", token)
        return bool(data.get("protected", False))
    except Exception:
        return False


def parse_iso(ts: str | None) -> dt.datetime:
    if not ts:
        return dt.datetime(1970, 1, 1, tzinfo=dt.timezone.utc)
    return dt.datetime.fromisoformat(ts.replace("Z", "+00:00"))


def fmt_relative(ts: str | None, now: dt.datetime) -> str:
    if not ts:
        return "-"
    delta = max(dt.timedelta(0), now - parse_iso(ts))
    secs = int(delta.total_seconds())
    if secs < 3600:
        mins = max(1, secs // 60)
        return f"{mins}m ago"
    if secs < 86400:
        return f"{secs // 3600}h ago"
    days = secs // 86400
    if days < 30:
        return f"{days}d ago"
    return parse_iso(ts).strftime("%b %d")


def fmt_bytes(num_bytes: int) -> str:
    if num_bytes >= 1_000_000:
        return f"{num_bytes / 1_000_000:.1f} MB"
    if num_bytes >= 1_000:
        return f"{num_bytes / 1_000:.0f} KB"
    return f"{num_bytes} B"


def fmt_num(value: int) -> str:
    return f"{value:,}"


def trunc(text: str, max_len: int) -> str:
    clean = " ".join((text or "").split())
    if len(clean) <= max_len:
        return clean
    return clean[: max_len - 1].rstrip() + "…"


def esc(text: str) -> str:
    return html.escape(str(text), quote=True)


def collect_telemetry(token: str) -> dict[str, Any]:
    now = dt.datetime.now(dt.timezone.utc)
    gql = github_https_json(
        "POST",
        "/graphql",
        token,
        {"query": GRAPHQL_QUERY, "variables": {"login": OWNER}},
    )
    if gql.get("errors"):
        raise RuntimeError(f"GraphQL errors: {gql['errors']}")

    user = gql["data"]["user"]
    contrib = user["contributionsCollection"]
    raw_repos = [
        r
        for r in (user["repositories"]["nodes"] or [])
        if r and not r.get("isArchived") and not r.get("isEmpty")
    ]

    # Parallel branch-protection status checks across own public non-fork repos
    branch_tasks = [
        (r["name"], ((r.get("defaultBranchRef") or {}).get("name") or ""))
        for r in raw_repos
    ]
    protected_map: dict[str, bool] = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
        futs = {
            pool.submit(check_branch_protected, name, br, token): name
            for name, br in branch_tasks
        }
        for fut in concurrent.futures.as_completed(futs):
            protected_map[futs[fut]] = fut.result()

    total_stars = 0
    total_forks = 0
    raptor_count = 0
    protected_count = 0
    lang_bytes: dict[str, int] = {}
    lang_colors: dict[str, str] = {}
    recent_repos: list[dict[str, Any]] = []
    merged_prs: list[dict[str, Any]] = []

    for r in raw_repos:
        name = r["name"]
        stars = int(r.get("stargazerCount") or 0)
        forks = int(r.get("forkCount") or 0)
        total_stars += stars
        total_forks += forks

        wf_entries = ((r.get("workflows") or {}).get("entries") or [])
        has_raptor = any("raptor" in (e.get("name") or "").lower() for e in wf_entries)
        is_protected = protected_map.get(name, False)
        if has_raptor:
            raptor_count += 1
        if is_protected:
            protected_count += 1

        for edge in ((r.get("languages") or {}).get("edges") or []):
            lname = (edge.get("node") or {}).get("name") or ""
            lcolor = (edge.get("node") or {}).get("color") or DEFAULT_LANG_COLOR
            lsize = int(edge.get("size") or 0)
            if lname and lsize > 0:
                lang_bytes[lname] = lang_bytes.get(lname, 0) + lsize
                lang_colors[lname] = lcolor

        hist_nodes = ((((r.get("defaultBranchRef") or {}).get("target") or {}).get("history") or {}).get("nodes") or [])
        headline = hist_nodes[0].get("messageHeadline", "") if hist_nodes else ""
        prim = r.get("primaryLanguage") or {}
        if name.lower() != OWNER.lower():
            recent_repos.append(
                {
                    "name": name,
                    "stars": stars,
                    "pushedAt": r.get("pushedAt"),
                    "rel": fmt_relative(r.get("pushedAt"), now),
                    "lang": prim.get("name") or "Multi",
                    "langColor": prim.get("color") or DEFAULT_LANG_COLOR,
                    "headline": headline,
                    "protected": is_protected,
                    "raptor": has_raptor,
                }
            )

        for pr in ((r.get("pullRequests") or {}).get("nodes") or []):
            if not pr or not pr.get("mergedAt"):
                continue
            author = ((pr.get("author") or {}).get("login") or "").lower()
            if author in (OWNER.lower(), ""):
                merged_prs.append(
                    {
                        "repo": name,
                        "number": pr["number"],
                        "title": pr.get("title") or "",
                        "mergedAt": pr["mergedAt"],
                        "rel": fmt_relative(pr["mergedAt"], now),
                    }
                )

    recent_repos.sort(key=lambda x: parse_iso(x["pushedAt"]), reverse=True)
    merged_prs.sort(key=lambda x: parse_iso(x["mergedAt"]), reverse=True)

    sorted_langs = sorted(lang_bytes.items(), key=lambda kv: kv[1], reverse=True)
    total_lang_bytes = sum(lang_bytes.values()) or 1
    top_langs = [
        {
            "name": lname,
            "bytes": lbytes,
            "pct": round(100.0 * lbytes / total_lang_bytes, 1),
            "color": lang_colors.get(lname, DEFAULT_LANG_COLOR),
        }
        for lname, lbytes in sorted_langs[:8]
    ]
    other_bytes = sum(b for _, b in sorted_langs[8:])
    if other_bytes > 0:
        top_langs.append(
            {
                "name": "Other",
                "bytes": other_bytes,
                "pct": round(100.0 * other_bytes / total_lang_bytes, 1),
                "color": DEFAULT_LANG_COLOR,
            }
        )

    return {
        "generated_at": now.strftime("%Y-%m-%d %H:%M UTC"),
        "owner": OWNER,
        "followers": int((user.get("followers") or {}).get("totalCount") or 0),
        "following": int((user.get("following") or {}).get("totalCount") or 0),
        "own_public_repos": len(raw_repos),
        "total_stars": total_stars,
        "total_forks": total_forks,
        "protected_repos": protected_count,
        "raptor_repos": raptor_count,
        "contributions_1y": int((contrib.get("contributionCalendar") or {}).get("totalContributions") or 0),
        "commits_1y": int(contrib.get("totalCommitContributions") or 0),
        "prs_1y": int(contrib.get("totalPullRequestContributions") or 0),
        "top_langs": top_langs,
        "total_code_bytes": total_lang_bytes,
        "recent_repos": recent_repos[:6],
        "recent_prs": merged_prs[:6],
    }


def render_metrics_svg(data: dict[str, Any], theme_name: str) -> str:
    t = THEMES[theme_name]
    w, h = 880, 198
    tiles = [
        (
            "CONTRIBUTIONS (1Y)",
            fmt_num(data["contributions_1y"]),
            f"{fmt_num(data['commits_1y'])} commits · {fmt_num(data['prs_1y'])} PRs",
            t["accent2"],
        ),
        (
            "OWN PUBLIC REPOS",
            str(data["own_public_repos"]),
            "Non-fork authored projects",
            t["accent"],
        ),
        (
            "SECURITY POSTURE",
            f"{data['protected_repos']}/{data['own_public_repos']}",
            f"Protected · {data['raptor_repos']} RAPTOR-gated",
            t["accent3"],
        ),
        (
            "STARS & FORKS",
            f"{fmt_num(data['total_stars'])} ★",
            f"{fmt_num(data['total_forks'])} community forks",
            t["accent4"],
        ),
        (
            "FOLLOWERS",
            fmt_num(data["followers"]),
            f"Following {fmt_num(data['following'])}",
            t["accent"],
        ),
    ]

    tile_w = 158
    gap = 12
    start_x = 20
    tile_y = 58
    tile_h = 118

    tiles_xml = []
    for idx, (label, val, sub, color) in enumerate(tiles):
        x = start_x + idx * (tile_w + gap)
        tiles_xml.append(
            f"""  <g transform="translate({x}, {tile_y})">
    <rect width="{tile_w}" height="{tile_h}" rx="10" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1"/>
    <rect x="0" y="0" width="{tile_w}" height="3" rx="1.5" fill="{color}"/>
    <text x="14" y="27" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif" font-size="10.5" font-weight="700" letter-spacing="0.6" fill="{t['muted']}">{esc(label)}</text>
    <text x="14" y="68" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif" font-size="27" font-weight="800" fill="{t['title']}">{esc(val)}</text>
    <text x="14" y="96" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif" font-size="10" fill="{t['muted']}">{esc(trunc(sub, 26))}</text>
  </g>"""
        )

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Live GitHub Telemetry for {OWNER}">
  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="12" fill="{t['card']}" stroke="{t['border']}" stroke-width="1"/>
  <circle cx="28" cy="29" r="5" fill="{t['accent2']}"/>
  <text x="42" y="34" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif" font-size="13.5" font-weight="700" letter-spacing="0.4" fill="{t['title']}">LIVE GITHUB TELEMETRY · @{OWNER}</text>
  <rect x="650" y="15" width="210" height="26" rx="13" fill="{t['pill_bg']}" stroke="{t['pill_border']}" stroke-width="1"/>
  <text x="755" y="32" text-anchor="middle" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif" font-size="11" font-weight="600" fill="{t['muted']}">Synced {esc(data['generated_at'])}</text>
{chr(10).join(tiles_xml)}
</svg>
"""
    ET.fromstring(svg)
    return svg


def render_languages_svg(data: dict[str, Any], theme_name: str) -> str:
    t = THEMES[theme_name]
    w, h = 880, 188
    langs = data["top_langs"]
    bar_x, bar_y, bar_w, bar_h = 20, 56, 840, 14

    segments = []
    cursor = float(bar_x)
    bar_end = float(bar_x + bar_w)
    total_pct = sum(item["pct"] for item in langs) or 100.0
    for idx, item in enumerate(langs):
        remaining = max(0.0, bar_end - cursor)
        if remaining <= 0.0:
            break
        if idx < len(langs) - 1:
            seg_w = min(remaining, max(2.0, bar_w * item["pct"] / total_pct))
        else:
            seg_w = remaining
        seg_color = theme_lang_color(item["name"], item["color"], theme_name)
        segments.append(
            f'    <rect x="{cursor:.1f}" y="{bar_y}" width="{seg_w:.1f}" height="{bar_h}" fill="{esc(seg_color)}"/>'
        )
        cursor += seg_w

    legend_items = []
    col_w = 210
    for idx, item in enumerate(langs[:8]):
        col = idx % 4
        row = idx // 4
        lx = 22 + col * col_w
        ly = 98 + row * 40
        dot_color = theme_lang_color(item["name"], item["color"], theme_name)
        legend_items.append(
            f"""  <g transform="translate({lx}, {ly})">
    <circle cx="6" cy="5" r="5" fill="{esc(dot_color)}"/>
    <text x="18" y="9" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif" font-size="12.5" font-weight="700" fill="{t['title']}">{esc(trunc(item['name'], 14))}</text>
    <text x="18" y="25" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif" font-size="11" fill="{t['muted']}">{item['pct']:.1f}% · {esc(fmt_bytes(item['bytes']))}</text>
  </g>"""
        )

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Language Distribution for {OWNER}">
  <defs>
    <clipPath id="langBarClip">
      <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="7"/>
    </clipPath>
  </defs>
  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="12" fill="{t['card']}" stroke="{t['border']}" stroke-width="1"/>
  <text x="20" y="34" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif" font-size="13.5" font-weight="700" letter-spacing="0.4" fill="{t['title']}">LANGUAGE DISTRIBUTION · OWN PUBLIC CODEBASE ({esc(fmt_bytes(data['total_code_bytes']))})</text>
  <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="7" fill="{t['bar_bg']}"/>
  <g clip-path="url(#langBarClip)">
{chr(10).join(segments)}
  </g>
{chr(10).join(legend_items)}
</svg>
"""
    ET.fromstring(svg)
    return svg


def render_activity_svg(data: dict[str, Any], theme_name: str) -> str:
    t = THEMES[theme_name]
    w, h = 880, 326
    left_x, right_x = 20, 450
    col_w = 410

    repo_rows = []
    for idx, r in enumerate(data["recent_repos"][:6]):
        y = 84 + idx * 38
        row_bg = f'<rect x="{left_x}" y="{y-16}" width="{col_w}" height="34" rx="6" fill="{t["row_alt"]}"/>' if idx % 2 == 0 else ""
        badge = "🛡️" if (r["protected"] and r["raptor"]) else ""
        dot_color = theme_lang_color(r["lang"], r["langColor"], theme_name)
        repo_rows.append(
            f"""  {row_bg}
  <circle cx="{left_x + 12}" cy="{y - 3}" r="4.5" fill="{esc(dot_color)}"/>
  <text x="{left_x + 24}" y="{y + 1}" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif" font-size="12" font-weight="700" fill="{t['accent']}">{esc(trunc(r['name'], 20))}</text>
  <text x="{left_x + col_w - 10}" y="{y + 1}" text-anchor="end" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif" font-size="10.5" fill="{t['muted']}">{esc(r['lang'])} · {esc(r['rel'])} {badge}</text>
  <text x="{left_x + 24}" y="{y + 14}" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif" font-size="10.5" fill="{t['muted']}">{esc(trunc(r['headline'], 54))}</text>"""
        )

    pr_rows = []
    for idx, pr in enumerate(data["recent_prs"][:6]):
        y = 84 + idx * 38
        row_bg = f'<rect x="{right_x}" y="{y-16}" width="{col_w}" height="34" rx="6" fill="{t["row_alt"]}"/>' if idx % 2 == 0 else ""
        pr_rows.append(
            f"""  {row_bg}
  <circle cx="{right_x + 12}" cy="{y - 3}" r="4.5" fill="{t['accent3']}"/>
  <text x="{right_x + 24}" y="{y + 1}" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif" font-size="12" font-weight="700" fill="{t['title']}">{esc(trunc(pr['repo'], 20))} #{pr['number']}</text>
  <text x="{right_x + col_w - 10}" y="{y + 1}" text-anchor="end" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif" font-size="10.5" fill="{t['accent2']}">Merged · {esc(pr['rel'])}</text>
  <text x="{right_x + 24}" y="{y + 14}" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif" font-size="10.5" fill="{t['muted']}">{esc(trunc(pr['title'], 54))}</text>"""
        )

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Live Recent Activity for {OWNER}">
  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="12" fill="{t['card']}" stroke="{t['border']}" stroke-width="1"/>
  <text x="20" y="34" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif" font-size="13.5" font-weight="700" letter-spacing="0.4" fill="{t['title']}">RECENTLY ACTIVE REPOSITORIES &amp; SHIPPED PRS · LIVE FEED</text>
  <line x1="20" y1="46" x2="{w-20}" y2="46" stroke="{t['border']}" stroke-width="1"/>
  <text x="{left_x}" y="62" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif" font-size="11" font-weight="700" letter-spacing="0.6" fill="{t['muted']}">MOST RECENTLY PUSHED REPOS</text>
  <text x="{right_x}" y="62" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif" font-size="11" font-weight="700" letter-spacing="0.6" fill="{t['muted']}">LATEST MERGED PULL REQUESTS</text>
{chr(10).join(repo_rows)}
{chr(10).join(pr_rows)}
</svg>
"""
    ET.fromstring(svg)
    return svg


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate live GitHub profile SVG dashboard cards.")
    parser.add_argument("--out-dir", default="dynamic_assets", help="Directory to write generated SVGs and JSON.")
    args = parser.parse_args()

    out_dir = pathlib.Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    token = resolve_token()
    data = collect_telemetry(token)

    for theme in ("dark", "light"):
        (out_dir / f"metrics-{theme}.svg").write_text(render_metrics_svg(data, theme), encoding="utf-8")
        (out_dir / f"languages-{theme}.svg").write_text(render_languages_svg(data, theme), encoding="utf-8")
        (out_dir / f"activity-{theme}.svg").write_text(render_activity_svg(data, theme), encoding="utf-8")

    (out_dir / "profile-data.json").write_text(json.dumps(data, indent=2), encoding="utf-8")
    print(
        f"[OK] Generated 6 validated SVGs + profile-data.json in {out_dir} "
        f"(repos={data['own_public_repos']}, protected={data['protected_repos']}, "
        f"raptor={data['raptor_repos']}, contribs_1y={data['contributions_1y']})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
