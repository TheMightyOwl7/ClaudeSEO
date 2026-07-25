import os
import json
import glob
import argparse
from datetime import datetime, timezone
from html import escape
import paths

from report import (
    classify_referrer, attribute_channels, organic_share,
    bounce_rate, avg_session, parse_utm, load_events,
    filter_events, load_all_snapshots, SOCIAL_DISPLAY,
    fmt_dur,
)

SITES = {
    "accetutors": "accetutors.co.za",
    "verterelabs": "verterelabs.co.za",
    "moreromedia": "moreromedia.co.za",
}

CLIENT_NAMES = {
    "accetutors": "ACCE Tutors",
    "verterelabs": "Vertere Labs",
    "moreromedia": "Morero Media",
}


# ── Helpers ──────────────────────────────────────────────────────────────────

def delta_html(cur, prior, invert=False):
    """Return a coloured delta badge. invert=True means lower is better (bounce rate)."""
    if prior == 0:
        return f'<span class="text-slate-400 text-xs">no prior data</span>'
    diff = cur - prior
    pct = diff / prior * 100
    positive = diff > 0
    if invert:
        positive = not positive
    cls = "text-emerald-600" if positive else "text-red-500"
    arrow = "↑" if diff > 0 else "↓"
    sign = "+" if diff > 0 else ""
    return f'<span class="{cls} text-xs font-medium">{arrow} {sign}{diff:,} ({sign}{pct:.0f}% MoM)</span>'


def delta_pp_html(cur, prior, invert=False):
    """Percentage-point delta (for bounce rate, organic share)."""
    if cur is None or prior is None:
        return '<span class="text-slate-400 text-xs">—</span>'
    diff = cur - prior
    positive = diff > 0
    if invert:
        positive = not positive
    cls = "text-emerald-600" if positive else "text-red-500"
    arrow = "↑" if diff > 0 else "↓"
    sign = "+" if diff > 0 else ""
    return f'<span class="{cls} text-xs font-medium">{arrow} {sign}{diff:.1f}pp MoM</span>'


def bar_html(value, max_value, color="bg-indigo-500"):
    pct = round(value / max_value * 100) if max_value else 0
    return f'<div class="h-1.5 rounded-full bg-slate-100 mt-1"><div class="h-1.5 rounded-full {color}" style="width:{pct}%"></div></div>'


def pos_delta_html(cur, prior):
    """Position delta badge — lower position number = better ranking."""
    if cur is None or prior is None:
        return '<span class="text-slate-400 text-xs">—</span>'
    diff = round(cur - prior, 1)
    if diff == 0:
        return '<span class="text-slate-400 text-xs">±0.0</span>'
    better = diff < 0
    cls = "text-emerald-600" if better else "text-red-500"
    arrow = "↓" if diff < 0 else "↑"
    sign = "" if diff < 0 else "+"
    return f'<span class="{cls} text-xs font-medium">{arrow} {sign}{diff:.1f} pos MoM</span>'


def _gpos(p):
    return f"{p:.1f}" if p else "—"


def _gctr(c):
    return f"{c * 100:.2f}%" if c is not None else "—"


def build_gsc_section(wc, wp, mc, mp):
    """Search Console block: KPI cards + top queries + ranking opportunities + top pages.
    Returns '' when GSC isn't connected, so the section vanishes cleanly."""
    def gsc(w):
        return w.get("gsc") or {}

    if not gsc(wc) and not gsc(mc):
        return ""

    def tot(w):
        return gsc(w).get("totals") or {}

    mct, mpt = tot(mc), tot(mp)
    clicks, imps = mct.get("clicks", 0), mct.get("impressions", 0)
    ctr, pos = mct.get("ctr"), mct.get("position")

    kpis = f'''
  <div class="grid grid-cols-4 gap-6">
    <div class="bg-white rounded-xl border border-slate-200 p-6">
      <p class="text-xs font-medium text-slate-500 uppercase tracking-wide">Search Clicks</p>
      <p class="text-3xl font-bold text-slate-800 mt-1">{clicks:,}</p>
      {delta_html(clicks, mpt.get("clicks", 0))}
    </div>
    <div class="bg-white rounded-xl border border-slate-200 p-6">
      <p class="text-xs font-medium text-slate-500 uppercase tracking-wide">Impressions</p>
      <p class="text-3xl font-bold text-slate-800 mt-1">{imps:,}</p>
      {delta_html(imps, mpt.get("impressions", 0))}
    </div>
    <div class="bg-white rounded-xl border border-slate-200 p-6">
      <p class="text-xs font-medium text-slate-500 uppercase tracking-wide">Avg CTR</p>
      <p class="text-3xl font-bold text-slate-800 mt-1">{_gctr(ctr)}</p>
      {delta_pp_html(ctr * 100 if ctr is not None else None, mpt.get("ctr") * 100 if mpt.get("ctr") is not None else None)}
    </div>
    <div class="bg-white rounded-xl border border-slate-200 p-6">
      <p class="text-xs font-medium text-slate-500 uppercase tracking-wide">Avg Position</p>
      <p class="text-3xl font-bold text-slate-800 mt-1">{_gpos(pos)}</p>
      {pos_delta_html(pos, mpt.get("position"))}
    </div>
  </div>'''

    queries = sorted(gsc(mc).get("query", []), key=lambda r: r["impressions"], reverse=True)
    q_rows = "".join(
        f'<tr class="border-b border-slate-100"><td class="py-2 pr-3 text-slate-700">{escape(r["query"])}</td>'
        f'<td class="py-2 px-2 text-right tabular-nums">{r["impressions"]:,}</td>'
        f'<td class="py-2 px-2 text-right tabular-nums">{r["clicks"]:,}</td>'
        f'<td class="py-2 pl-2 text-right tabular-nums">{_gpos(r["position"])}</td></tr>'
        for r in queries[:12]
    ) or '<tr><td class="py-3 text-slate-400 text-sm" colspan="4">No query data yet — GSC needs a few days.</td></tr>'

    opps = sorted(
        [r for r in queries if r["position"] and r["position"] > 10 and r["impressions"] >= 3],
        key=lambda r: r["impressions"], reverse=True,
    )
    o_rows = "".join(
        f'<tr class="border-b border-slate-100"><td class="py-2 pr-3 text-slate-700">{escape(r["query"])}</td>'
        f'<td class="py-2 px-2 text-right tabular-nums">{r["impressions"]:,}</td>'
        f'<td class="py-2 pl-2 text-right tabular-nums text-amber-600">{_gpos(r["position"])}</td></tr>'
        for r in opps[:12]
    ) or '<tr><td class="py-3 text-slate-400 text-sm" colspan="3">None flagged this window.</td></tr>'

    pages = sorted(gsc(mc).get("page", []), key=lambda r: (r["clicks"], r["impressions"]), reverse=True)
    p_rows = "".join(
        f'<tr class="border-b border-slate-100"><td class="py-2 pr-3 text-slate-700 truncate max-w-xs">{escape(r["page"])}</td>'
        f'<td class="py-2 px-2 text-right tabular-nums">{r["clicks"]:,}</td>'
        f'<td class="py-2 px-2 text-right tabular-nums">{r["impressions"]:,}</td>'
        f'<td class="py-2 px-2 text-right tabular-nums">{_gctr(r["ctr"])}</td>'
        f'<td class="py-2 pl-2 text-right tabular-nums">{_gpos(r["position"])}</td></tr>'
        for r in pages[:10]
    ) or '<tr><td class="py-3 text-slate-400 text-sm" colspan="5">No page data yet.</td></tr>'

    return f'''
  <!-- Section: Search Performance (Google Search Console) -->
  <div class="flex items-center gap-3 pt-2">
    <div class="w-8 h-8 bg-blue-100 rounded-lg flex items-center justify-center">
      <svg class="w-4 h-4 text-blue-600" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"/></svg>
    </div>
    <h2 class="text-lg font-semibold text-slate-700">Search Performance <span class="text-sm font-normal text-slate-400">· Google Search Console</span></h2>
  </div>
{kpis}
  <p class="text-xs text-slate-400 -mt-2">Position: lower is better (1 = top of page 1, ~10 = bottom of page 1). Deltas are month-over-month.</p>

  <div class="grid grid-cols-2 gap-6">
    <div class="bg-white rounded-xl border border-slate-200 p-6">
      <h3 class="font-semibold text-slate-700 mb-3">Top Queries</h3>
      <table class="w-full text-sm"><thead><tr class="text-xs text-slate-400 uppercase tracking-wide border-b border-slate-200">
        <th class="text-left font-medium pb-2">Query</th><th class="text-right font-medium pb-2 px-2">Impr.</th><th class="text-right font-medium pb-2 px-2">Clicks</th><th class="text-right font-medium pb-2">Pos.</th>
      </tr></thead><tbody>{q_rows}</tbody></table>
    </div>
    <div class="bg-white rounded-xl border border-slate-200 p-6">
      <h3 class="font-semibold text-slate-700 mb-1">Opportunities</h3>
      <p class="text-xs text-slate-400 mb-3">Seen but ranking page 2+ (pos &gt; 10) — biggest upside from content.</p>
      <table class="w-full text-sm"><thead><tr class="text-xs text-slate-400 uppercase tracking-wide border-b border-slate-200">
        <th class="text-left font-medium pb-2">Query</th><th class="text-right font-medium pb-2 px-2">Impr.</th><th class="text-right font-medium pb-2">Pos.</th>
      </tr></thead><tbody>{o_rows}</tbody></table>
    </div>
  </div>

  <div class="bg-white rounded-xl border border-slate-200 p-6">
    <h3 class="font-semibold text-slate-700 mb-3">Top Pages by Search</h3>
    <table class="w-full text-sm"><thead><tr class="text-xs text-slate-400 uppercase tracking-wide border-b border-slate-200">
      <th class="text-left font-medium pb-2">Page</th><th class="text-right font-medium pb-2 px-2">Clicks</th><th class="text-right font-medium pb-2 px-2">Impr.</th><th class="text-right font-medium pb-2 px-2">CTR</th><th class="text-right font-medium pb-2">Pos.</th>
    </tr></thead><tbody>{p_rows}</tbody></table>
  </div>'''


def social_placeholder(platform):
    return f'''
        <div class="text-center py-4">
            <div class="text-slate-300 text-3xl mb-2">⚡</div>
            <p class="text-xs text-slate-400 leading-relaxed">
                Connect your {platform} account<br>to see post reach, engagement,<br>and follower growth here.
            </p>
            <div class="mt-3 inline-block px-3 py-1 bg-slate-100 text-slate-500 text-xs rounded-full">Coming soon</div>
        </div>'''


# ── Template ─────────────────────────────────────────────────────────────────

HTML_TEMPLATE = """\
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{client_name} — Analytics Report</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.0/dist/chart.umd.min.js"></script>
</head>
<body class="bg-slate-50 text-slate-800" style="font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif;">

<!-- Header -->
<header class="bg-white border-b border-slate-200">
  <div class="max-w-6xl mx-auto px-8 py-6 flex justify-between items-center">
    <div>
      <h1 class="text-2xl font-bold text-slate-900">{client_name}</h1>
      <p class="text-slate-500 text-sm mt-0.5">Monthly Analytics &bull; {period}</p>
    </div>
    <div class="text-right">
      <div class="text-xs text-slate-400 uppercase tracking-wide">Prepared by</div>
      <div class="font-semibold text-indigo-600">Vertere Labs</div>
      <div class="text-xs text-slate-400">{generated_date}</div>
    </div>
  </div>
</header>

<main class="max-w-6xl mx-auto px-8 py-8 space-y-6">

  <!-- Section: Website -->
  <div class="flex items-center gap-3">
    <div class="w-8 h-8 bg-indigo-100 rounded-lg flex items-center justify-center">
      <svg class="w-4 h-4 text-indigo-600" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z"/></svg>
    </div>
    <h2 class="text-lg font-semibold text-slate-700">Website Performance</h2>
    <span class="text-sm text-slate-400">{domain}</span>
  </div>

  <!-- Metric cards -->
  <div class="grid grid-cols-2 md:grid-cols-4 gap-4">
    <div class="bg-white rounded-xl border border-slate-200 p-5">
      <div class="text-3xl font-bold text-slate-900">{pageviews}</div>
      <div class="text-slate-500 text-sm mt-1">Pageviews</div>
      <div class="mt-2">{pv_delta}</div>
    </div>
    <div class="bg-white rounded-xl border border-slate-200 p-5">
      <div class="text-3xl font-bold text-slate-900">{visitors}</div>
      <div class="text-slate-500 text-sm mt-1">Unique Visitors</div>
      <div class="mt-2">{vis_delta}</div>
    </div>
    <div class="bg-white rounded-xl border border-slate-200 p-5">
      <div class="text-3xl font-bold text-slate-900">{bounce_pct}%</div>
      <div class="text-slate-500 text-sm mt-1">Bounce Rate</div>
      <div class="mt-2">{br_delta}</div>
    </div>
    <div class="bg-white rounded-xl border border-slate-200 p-5">
      <div class="text-3xl font-bold text-slate-900">{organic_pct}%</div>
      <div class="text-slate-500 text-sm mt-1">Organic Traffic</div>
      <div class="mt-2">{org_delta}</div>
    </div>
  </div>

  <!-- Charts row -->
  <div class="grid grid-cols-5 gap-6">
    <!-- Channel donut (2 cols) -->
    <div class="col-span-2 bg-white rounded-xl border border-slate-200 p-6">
      <h3 class="font-semibold text-slate-700 mb-5">Traffic Sources</h3>
      <div class="flex items-center gap-6">
        <div style="width:140px;height:140px;flex-shrink:0">
          <canvas id="channelChart"></canvas>
        </div>
        <div class="space-y-3 flex-1 min-w-0">
{channel_legend}
        </div>
      </div>
    </div>

    <!-- Daily traffic (3 cols) -->
    <div class="col-span-3 bg-white rounded-xl border border-slate-200 p-6">
      <h3 class="font-semibold text-slate-700 mb-5">Daily Traffic — This Month</h3>
      <div style="height:140px">
        <canvas id="trafficChart"></canvas>
      </div>
    </div>
  </div>

  <!-- Top pages + referrers row -->
  <div class="grid grid-cols-2 gap-6">
    <!-- Top pages -->
    <div class="bg-white rounded-xl border border-slate-200 p-6">
      <h3 class="font-semibold text-slate-700 mb-4">Top Pages</h3>
      <div class="space-y-3">
{top_pages_html}
      </div>
    </div>

    <!-- Top referrers -->
    <div class="bg-white rounded-xl border border-slate-200 p-6">
      <h3 class="font-semibold text-slate-700 mb-4">Top Referrers</h3>
      <div class="space-y-3">
{top_referrers_html}
      </div>
    </div>
  </div>

  <!-- UTM campaigns (shown only if data exists) -->
{utm_section}
{gsc_section}

  <!-- Section: Social Media -->
  <div class="flex items-center gap-3 pt-2">
    <div class="w-8 h-8 bg-pink-100 rounded-lg flex items-center justify-center">
      <svg class="w-4 h-4 text-pink-600" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4.318 6.318a4.5 4.5 0 000 6.364L12 20.364l7.682-7.682a4.5 4.5 0 00-6.364-6.364L12 7.636l-1.318-1.318a4.5 4.5 0 00-6.364 0z"/></svg>
    </div>
    <h2 class="text-lg font-semibold text-slate-700">Social Media</h2>
  </div>

  <!-- Social referral summary -->
  <div class="bg-white rounded-xl border border-slate-200 p-5">
    <div class="flex items-center justify-between mb-4">
      <h3 class="font-semibold text-slate-700">Referral Traffic from Social</h3>
      <span class="text-xs text-slate-400">via website analytics</span>
    </div>
    <div class="grid grid-cols-3 gap-4">
{social_referral_cards}
    </div>
    <p class="text-xs text-slate-400 mt-4">{social_insight}</p>
  </div>

  <!-- Platform engagement cards (API-driven, placeholders for now) -->
  <div class="grid grid-cols-3 gap-4">

    <!-- Instagram -->
    <div class="bg-white rounded-xl border border-slate-200 p-6">
      <div class="flex items-center justify-between mb-4">
        <div class="flex items-center gap-2">
          <div class="w-7 h-7 rounded-lg flex items-center justify-center" style="background:linear-gradient(135deg,#833ab4,#fd1d1d,#fcb045)">
            <span class="text-white text-xs font-bold">IG</span>
          </div>
          <span class="font-semibold text-slate-700">Instagram</span>
        </div>
{instagram_status}
      </div>
{instagram_content}
    </div>

    <!-- Facebook -->
    <div class="bg-white rounded-xl border border-slate-200 p-6">
      <div class="flex items-center justify-between mb-4">
        <div class="flex items-center gap-2">
          <div class="w-7 h-7 rounded-lg bg-blue-600 flex items-center justify-center">
            <span class="text-white text-xs font-bold">f</span>
          </div>
          <span class="font-semibold text-slate-700">Facebook</span>
        </div>
{facebook_status}
      </div>
{facebook_content}
    </div>

    <!-- LinkedIn -->
    <div class="bg-white rounded-xl border border-slate-200 p-6">
      <div class="flex items-center justify-between mb-4">
        <div class="flex items-center gap-2">
          <div class="w-7 h-7 rounded-lg bg-blue-700 flex items-center justify-center">
            <span class="text-white text-xs font-bold">in</span>
          </div>
          <span class="font-semibold text-slate-700">LinkedIn</span>
        </div>
{linkedin_status}
      </div>
{linkedin_content}
    </div>

  </div>

  <!-- Section: Marketing Events -->
{events_section}

  <!-- Section: Historical trend (shown only if 2+ snapshots) -->
{trend_section}

</main>

<!-- Footer -->
<footer class="mt-12 border-t border-slate-200 bg-white">
  <div class="max-w-6xl mx-auto px-8 py-5 flex justify-between items-center text-xs text-slate-400">
    <span>{domain} &bull; {period}</span>
    <span>Vertere Labs Analytics &bull; {generated_date}</span>
  </div>
</footer>

<script>
// Channel donut
new Chart(document.getElementById('channelChart'), {{
  type: 'doughnut',
  data: {{
    labels: {channel_labels_json},
    datasets: [{{ data: {channel_data_json}, backgroundColor: ['#6366f1','#ec4899','#94a3b8','#f59e0b'], borderWidth: 0, hoverOffset: 4 }}]
  }},
  options: {{ cutout: '68%', plugins: {{ legend: {{ display: false }}, tooltip: {{ callbacks: {{ label: ctx => ' ' + ctx.label + ': ' + ctx.parsed }} }} }} }}
}});

// Daily traffic
new Chart(document.getElementById('trafficChart'), {{
  type: 'line',
  data: {{
    labels: {traffic_labels_json},
    datasets: [{{ data: {traffic_data_json}, borderColor: '#6366f1', backgroundColor: 'rgba(99,102,241,0.07)', borderWidth: 2, fill: true, tension: 0.4, pointRadius: 0, pointHoverRadius: 4 }}]
  }},
  options: {{
    responsive: true, maintainAspectRatio: false,
    plugins: {{ legend: {{ display: false }} }},
    scales: {{
      x: {{ grid: {{ display: false }}, ticks: {{ maxTicksLimit: 7, font: {{ size: 10 }} }} }},
      y: {{ grid: {{ color: '#f1f5f9' }}, ticks: {{ font: {{ size: 10 }} }}, beginAtZero: true }}
    }}
  }}
}});
</script>
</body>
</html>
"""


# ── Builders ─────────────────────────────────────────────────────────────────

def build_channel_legend(channels):
    colors = {
        "organic":  ("bg-indigo-500", "Organic Search"),
        "social":   ("bg-pink-500",   "Social Media"),
        "direct":   ("bg-slate-400",  "Direct"),
        "referral": ("bg-amber-400",  "Referral"),
    }
    total = channels["total"]
    rows = []
    for key in ["organic", "social", "direct", "referral"]:
        count = channels[key]
        if count == 0:
            continue
        dot_cls, label = colors[key]
        pct = round(count / total * 100) if total else 0
        rows.append(f"""\
          <div class="flex items-center justify-between gap-2">
            <div class="flex items-center gap-2 min-w-0">
              <div class="w-2.5 h-2.5 rounded-full {dot_cls} flex-shrink-0"></div>
              <span class="text-xs text-slate-600 truncate">{label}</span>
            </div>
            <div class="text-right flex-shrink-0">
              <span class="text-xs font-semibold text-slate-800">{count}</span>
              <span class="text-xs text-slate-400 ml-1">{pct}%</span>
            </div>
          </div>""")
    return "\n".join(rows)


def build_top_pages(paths):
    if not paths:
        return '        <p class="text-sm text-slate-400">No page data</p>'
    max_v = paths[0]["count"] if paths else 1
    rows = []
    for p in paths[:8]:
        name = escape(p["name"]) or "/"
        count = p["count"]
        bar = bar_html(count, max_v)
        rows.append(f"""\
        <div>
          <div class="flex items-center justify-between">
            <span class="text-sm text-slate-600 font-mono truncate" style="max-width:75%">{name}</span>
            <span class="text-sm font-semibold text-slate-800">{count:,}</span>
          </div>
          {bar}
        </div>""")
    return "\n".join(rows)


def build_top_referrers(refs):
    if not refs:
        return '        <p class="text-sm text-slate-400">No referrer data</p>'
    filtered = [r for r in refs if r["name"]][:8]
    if not filtered:
        return '        <p class="text-sm text-slate-400">No referrer data</p>'
    max_v = filtered[0]["count"] if filtered else 1
    channel_dot = {
        "organic": "bg-indigo-400",
        "social": "bg-pink-400",
        "referral": "bg-amber-400",
        "direct": "bg-slate-300",
    }
    rows = []
    for r in filtered:
        name = escape(r["name"])
        count = r["count"]
        ch = classify_referrer(r["name"])
        dot = channel_dot.get(ch, "bg-slate-300")
        bar = bar_html(count, max_v, dot)
        rows.append(f"""\
        <div>
          <div class="flex items-center justify-between gap-2">
            <div class="flex items-center gap-1.5 min-w-0">
              <div class="w-2 h-2 rounded-full {dot} flex-shrink-0"></div>
              <span class="text-sm text-slate-600 truncate">{name}</span>
            </div>
            <span class="text-sm font-semibold text-slate-800 flex-shrink-0">{count}</span>
          </div>
          {bar}
        </div>""")
    return "\n".join(rows)


def build_utm_section(utm_data):
    if not utm_data:
        return ""
    rows = "\n".join(
        f'          <tr class="border-t border-slate-100"><td class="py-2 text-sm text-slate-700">{escape(c["campaign"])}</td>'
        f'<td class="py-2 text-sm text-slate-500">{escape(c["source"] or "—")}</td>'
        f'<td class="py-2 text-sm text-slate-500">{escape(c["medium"] or "—")}</td>'
        f'<td class="py-2 text-sm font-semibold text-slate-800 text-right">{c["visits"]}</td></tr>'
        for c in utm_data
    )
    return f"""\
  <div class="bg-white rounded-xl border border-slate-200 p-6">
    <div class="flex items-center justify-between mb-4">
      <h3 class="font-semibold text-slate-700">Campaign Tracking (UTM)</h3>
      <span class="text-xs text-slate-400">This month</span>
    </div>
    <table class="w-full">
      <thead><tr class="text-xs text-slate-400 uppercase tracking-wide">
        <th class="text-left pb-2">Campaign</th><th class="text-left pb-2">Source</th>
        <th class="text-left pb-2">Medium</th><th class="text-right pb-2">Visits</th>
      </tr></thead>
      <tbody>{rows}</tbody>
    </table>
  </div>"""


def build_social_referral_cards(mc_refs):
    platform_visits = {}
    for r in mc_refs:
        if classify_referrer(r["name"]) == "social":
            p = SOCIAL_DISPLAY.get(r["name"].lower(), r["name"])
            platform_visits[p] = platform_visits.get(p, 0) + r["count"]

    platform_colors = {
        "Instagram": ("from-purple-500 to-pink-500", "IG"),
        "Facebook":  ("from-blue-600 to-blue-500", "f"),
        "LinkedIn":  ("from-blue-700 to-blue-600", "in"),
        "Twitter/X": ("from-slate-700 to-slate-600", "X"),
    }

    cards = []
    for platform in ["Instagram", "Facebook", "LinkedIn"]:
        count = platform_visits.get(platform, 0)
        grad, abbr = platform_colors.get(platform, ("from-slate-400 to-slate-500", "?"))
        cards.append(f"""\
      <div class="flex items-center gap-3 p-3 bg-slate-50 rounded-lg">
        <div class="w-8 h-8 rounded-lg bg-gradient-to-br {grad} flex items-center justify-center flex-shrink-0">
          <span class="text-white text-xs font-bold">{abbr}</span>
        </div>
        <div>
          <div class="text-xl font-bold text-slate-900">{count}</div>
          <div class="text-xs text-slate-500">{platform} visits</div>
        </div>
      </div>""")
    return "\n".join(cards)


def build_social_insight(mc_refs, domain):
    social_total = sum(r["count"] for r in mc_refs if classify_referrer(r["name"]) == "social")
    total = sum(r["count"] for r in mc_refs)
    if social_total == 0:
        return f"No social media referral traffic recorded this month for {domain}. Once social campaigns are active, referral counts will appear here."
    pct = round(social_total / total * 100) if total else 0
    parts = []
    for r in sorted(mc_refs, key=lambda x: x["count"], reverse=True):
        if classify_referrer(r["name"]) == "social":
            p = SOCIAL_DISPLAY.get(r["name"].lower(), r["name"])
            parts.append(f"{r['count']} from {p}")
    detail = ", ".join(parts)
    return f"Social media sent {social_total} visits to {domain} this month ({pct}% of all referrals) — {detail}. Connect platform APIs above to see post-level engagement data."


def build_events_section(events, mc):
    month_events = filter_events(events, mc["start_date"], mc["end_date"])
    if not month_events:
        return """\
  <div class="flex items-center gap-3 pt-2">
    <div class="w-8 h-8 bg-amber-100 rounded-lg flex items-center justify-center">
      <svg class="w-4 h-4 text-amber-600" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 7V3m8 4V3m-9 8h10M5 21h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z"/></svg>
    </div>
    <h2 class="text-lg font-semibold text-slate-700">Marketing Events</h2>
    <span class="text-sm text-slate-400">No events logged — add entries to events.yaml</span>
  </div>"""

    type_colors = {
        "seo":         ("bg-indigo-100 text-indigo-700", "SEO"),
        "social":      ("bg-pink-100 text-pink-700", "Social"),
        "advertising": ("bg-amber-100 text-amber-700", "Ads"),
        "content":     ("bg-green-100 text-green-700", "Content"),
        "technical":   ("bg-slate-100 text-slate-600", "Tech"),
        "general":     ("bg-slate-100 text-slate-600", "General"),
    }

    rows = []
    for e in sorted(month_events, key=lambda x: str(x.get("date", ""))):
        t = str(e.get("type", "general")).lower()
        badge_cls, badge_label = type_colors.get(t, ("bg-slate-100 text-slate-600", t.title()))
        desc = e.get("description", "")
        desc_html = f'<p class="text-xs text-slate-400 mt-0.5">{escape(desc)}</p>' if desc else ""
        rows.append(f"""\
        <div class="flex items-start gap-4 py-3 border-b border-slate-100 last:border-0">
          <div class="text-xs text-slate-400 w-20 flex-shrink-0 pt-0.5">{e.get('date')}</div>
          <div class="flex-shrink-0"><span class="px-2 py-0.5 text-xs font-medium rounded-full {badge_cls}">{badge_label}</span></div>
          <div class="min-w-0">
            <p class="text-sm font-medium text-slate-700">{escape(str(e.get('title', '')))}</p>
            {desc_html}
          </div>
        </div>""")

    rows_html = "\n".join(rows)
    return f"""\
  <div class="flex items-center gap-3 pt-2">
    <div class="w-8 h-8 bg-amber-100 rounded-lg flex items-center justify-center">
      <svg class="w-4 h-4 text-amber-600" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 7V3m8 4V3m-9 8h10M5 21h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z"/></svg>
    </div>
    <h2 class="text-lg font-semibold text-slate-700">Marketing Events</h2>
  </div>
  <div class="bg-white rounded-xl border border-slate-200 p-6">
{rows_html}
  </div>"""


def build_trend_section(all_snaps):
    if len(all_snaps) < 2:
        return ""
    rows = []
    for s in all_snaps:
        s_wc = s["windows"]["week_current"]
        org = organic_share(s_wc["metrics"]["referrer"])
        rows.append(f"""\
        <div class="flex items-center gap-4 py-2 border-b border-slate-100 last:border-0 text-sm">
          <span class="text-slate-400 w-24 flex-shrink-0">{s['snapshot_date']}</span>
          <span class="font-semibold text-slate-800 w-16">{s_wc['stats'].get('pageviews',0)} PVs</span>
          <span class="text-slate-600 w-20">{s_wc['stats'].get('visitors',0)} visitors</span>
          <span class="text-indigo-600">{f'{org}% organic' if org is not None else '—'}</span>
        </div>""")
    rows_html = "\n".join(rows)
    return f"""\
  <div class="flex items-center gap-3 pt-2">
    <div class="w-8 h-8 bg-slate-100 rounded-lg flex items-center justify-center">
      <svg class="w-4 h-4 text-slate-500" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 7h8m0 0v8m0-8l-8 8-4-4-6 6"/></svg>
    </div>
    <h2 class="text-lg font-semibold text-slate-700">Historical Trend</h2>
  </div>
  <div class="bg-white rounded-xl border border-slate-200 p-6">
{rows_html}
  </div>"""


def placeholder_status():
    return '<span class="text-xs px-2 py-0.5 bg-slate-100 text-slate-400 rounded-full">Not connected</span>'


def placeholder_content(platform):
    return f"""\
      <div class="text-center py-6">
        <div class="text-4xl mb-2 opacity-20">📊</div>
        <p class="text-xs text-slate-400 leading-relaxed">
          Connect your {platform} account<br>
          to see reach, impressions,<br>
          and post engagement here.
        </p>
      </div>"""


# ── Main generator ────────────────────────────────────────────────────────────

def generate_html(site_key, snapshot_date=None):
    snap_dir = paths.snapshots_dir(site_key)
    files = sorted(glob.glob(os.path.join(snap_dir, "*.json")))
    if not files:
        print(f"  No snapshots found for {site_key} — run: python pipeline/main.py snapshot")
        return None

    snap_path = os.path.join(snap_dir, f"{snapshot_date}.json") if snapshot_date else files[-1]
    with open(snap_path, "r", encoding="utf-8") as f:
        snapshot = json.load(f)

    all_snaps = load_all_snapshots(site_key)
    events = load_events(site_key)

    wc = snapshot["windows"]["week_current"]
    wp = snapshot["windows"]["week_prior"]
    mc = snapshot["windows"]["month_current"]
    mp = snapshot["windows"]["month_prior"]
    mc_s, mp_s = mc["stats"], mp["stats"]
    mc_refs = mc["metrics"]["referrer"]
    mp_refs = mp["metrics"]["referrer"]

    channels = attribute_channels(mc_refs)
    prev_channels = attribute_channels(mp_refs)

    mc_br = bounce_rate(mc_s)
    mp_br = bounce_rate(mp_s)
    mc_org = organic_share(mc_refs)
    mp_org = organic_share(mp_refs)

    # Chart data
    daily = mc.get("pageviews_daily", [])
    traffic_labels = json.dumps([d["date"][5:] for d in daily])  # MM-DD
    traffic_data = json.dumps([d["count"] for d in daily])
    channel_labels = json.dumps(["Organic", "Social", "Direct", "Referral"])
    channel_data = json.dumps([channels["organic"], channels["social"], channels["direct"], channels["referral"]])

    client_name = CLIENT_NAMES.get(site_key, site_key.title())
    domain = snapshot["domain"]
    period = mc["label"]

    utm_data = parse_utm(mc["metrics"].get("query", []))

    html = HTML_TEMPLATE.format(
        client_name=client_name,
        domain=domain,
        period=period,
        generated_date=datetime.now(timezone.utc).strftime("%d %b %Y"),

        pageviews=f"{mc_s.get('pageviews', 0):,}",
        visitors=f"{mc_s.get('visitors', 0):,}",
        bounce_pct=mc_br if mc_br is not None else "N/A",
        organic_pct=mc_org if mc_org is not None else "N/A",

        pv_delta=delta_html(mc_s.get("pageviews", 0), mp_s.get("pageviews", 0)),
        vis_delta=delta_html(mc_s.get("visitors", 0), mp_s.get("visitors", 0)),
        br_delta=delta_pp_html(mc_br, mp_br, invert=True),
        org_delta=delta_pp_html(mc_org, mp_org),

        channel_legend=build_channel_legend(channels),
        channel_labels_json=channel_labels,
        channel_data_json=channel_data,
        traffic_labels_json=traffic_labels,
        traffic_data_json=traffic_data,

        top_pages_html=build_top_pages(mc["metrics"].get("path", [])),
        top_referrers_html=build_top_referrers(mc_refs),
        utm_section=build_utm_section(utm_data),

        social_referral_cards=build_social_referral_cards(mc_refs),
        social_insight=build_social_insight(mc_refs, domain),

        instagram_status=placeholder_status(),
        facebook_status=placeholder_status(),
        linkedin_status=placeholder_status(),
        instagram_content=placeholder_content("Instagram"),
        facebook_content=placeholder_content("Facebook"),
        linkedin_content=placeholder_content("LinkedIn"),

        events_section=build_events_section(events, mc),
        trend_section=build_trend_section(all_snaps),
        gsc_section=build_gsc_section(wc, wp, mc, mp),
    )

    report_dir = paths.reports_dir(site_key)
    os.makedirs(report_dir, exist_ok=True)
    out_path = os.path.join(report_dir, f"{snapshot['snapshot_date']}.html")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"  Report written: {out_path}")
    return out_path


def main():
    parser = argparse.ArgumentParser(description="Generate HTML analytics dashboard")
    parser.add_argument("--site", choices=list(SITES.keys()))
    parser.add_argument("--snapshot-date", dest="snapshot_date", metavar="YYYY-MM-DD")
    args = parser.parse_args()

    sites = [args.site] if args.site else list(SITES.keys())
    for site_key in sites:
        print(f"Generating HTML report for {SITES[site_key]}...")
        generate_html(site_key, args.snapshot_date)
    print("\nDone.")


if __name__ == "__main__":
    main()
