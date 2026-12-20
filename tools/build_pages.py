#!/usr/bin/env python3
"""
tools/build_pages.py -- Generate a static GitHub Pages landing page + live SVG theorem DAG.

Reads docs/governance/THEOREM_DAG.json and emits <outdir>/index.html with:
  - Inline SVG of manuscript dependencies and a table of registered proof routes
  - Direct PDF links (Collatz_Residual.pdf & D2_Carrier_Bias_Order_Note.pdf)
  - Explicit epistemic status table and 1-command verification snippet

Pure Python standard library only.
Run:  python3 -B tools/build_pages.py --outdir _site
"""
from __future__ import annotations

import argparse
import html
import json
from pathlib import Path

if __package__:
    from .sop_gate import dependency_errors, registered_routes, supported_open_claims
else:
    from sop_gate import dependency_errors, registered_routes, supported_open_claims

ROOT = Path(__file__).resolve().parent.parent
DAG_PATH = ROOT / "docs" / "governance" / "THEOREM_DAG.json"


def _compute_layers(nodes: dict[str, dict]) -> dict[str, int]:
    """Topological depth for each node (0 for roots)."""
    memo: dict[str, int] = {}

    def depth(k: str) -> int:
        if k in memo:
            return memo[k]
        deps = [d for d in nodes.get(k, {}).get("deps", []) if d in nodes]
        memo[k] = 0 if not deps else 1 + max(depth(d) for d in deps)
        return memo[k]

    for k in nodes:
        depth(k)
    return memo


def _render_dag_svg(dag: dict) -> str:
    nodes = dag.get("nodes", {})
    layers = _compute_layers(nodes)

    by_layer: dict[int, list[str]] = {}
    for k, lv in layers.items():
        by_layer.setdefault(lv, []).append(k)
    for lv in by_layer:
        by_layer[lv].sort()

    col_w, row_h = 155, 52
    pad_x, pad_y = 24, 28
    box_w, box_h = 118, 34
    max_rows = max((len(v) for v in by_layer.values()), default=0)
    n_cols = max(by_layer, default=0) + 1
    width = pad_x * 2 + n_cols * col_w
    height = pad_y * 2 + max_rows * row_h

    pos: dict[str, tuple[int, int]] = {}
    for lv, keys in by_layer.items():
        y_off = (max_rows - len(keys)) * row_h // 2
        for i, k in enumerate(keys):
            x = pad_x + lv * col_w
            y = pad_y + y_off + i * row_h
            pos[k] = (x, y)

    edges: list[str] = []
    for k, meta in nodes.items():
        x2, y2 = pos[k]
        for d in meta.get("deps", []):
            if d in pos:
                x1, y1 = pos[d]
                edges.append(
                    f'<line x1="{x1 + box_w}" y1="{y1 + box_h // 2}" '
                    f'x2="{x2}" y2="{y2 + box_h // 2}" '
                    f'stroke="#94a3b8" stroke-width="1.2" opacity="0.7"/>'
                )
    boxes: list[str] = []
    for k, (x, y) in pos.items():
        title = nodes[k].get("name", k)
        boxes.append(
            f'<g><title>{html.escape(title)}</title>'
            f'<rect x="{x}" y="{y}" width="{box_w}" height="{box_h}" rx="6" '
            f'fill="#dcfce7" stroke="#15803d" stroke-width="1.5"/>'
            f'<text x="{x + box_w // 2}" y="{y + 21}" text-anchor="middle" '
            f'font-family="ui-monospace,SFMono-Regular,Menlo,monospace" font-size="12" '
            f'font-weight="600" fill="#14532d">{html.escape(k)}</text></g>'
        )

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'width="100%" style="max-width:{width}px;background:#fff;border:1px solid #e2e8f0;border-radius:8px">'
        + "".join(edges)
        + "".join(boxes)
        + "</svg>"
    )


def build_html(dag: dict, manuscript: str | None = None) -> str:
    routes_by_claim = registered_routes(dag["open"])
    if manuscript is not None:
        supported_open_claims(dag["open"], routes_by_claim, manuscript)
    svg = _render_dag_svg(dag)
    n_proved = len(dag.get("nodes", {}))
    def claim_link(key: str) -> str:
        name = html.escape(key, quote=True)
        return f'<a href="#claim-{name}"><code>{name}</code></a>'

    result_rows = []
    for key, claim in dag["nodes"].items():
        deps = ", ".join(claim_link(dep) for dep in claim["deps"])
        hypotheses = "; ".join(html.escape(hyp) for hyp in claim["hyp"])
        result_rows.append(
            f'<tr id="claim-{html.escape(key)}"><th scope="row">{html.escape(key)}</th>'
            f'<td>{html.escape(claim["name"])}</td><td>{html.escape(claim["domain"])}'
            f'<br>{hypotheses}</td><td>{deps or "None listed"}</td></tr>'
        )
    open_rows = []
    for k, routes in routes_by_claim.items():
        v = dag["open"][k]
        alternatives = [" and ".join(claim_link(dep) for dep in route) for route in routes]
        open_rows.append(
            f'<tr id="claim-{html.escape(k)}"><th scope="row"><code>{html.escape(k)}</code></th>'
            f"<td><span class='badge open'>{html.escape(str(v.get('status', 'UNRESOLVED')))}</span></td>"
            f"<td>{html.escape(str(v.get('statement', '')))}</td>"
            f"<td>{' <strong>or</strong> '.join(alternatives) or 'None listed'}</td></tr>"
        )
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width,initial-scale=1"/>
<title>When Remainders Are Retained — Structure and Descent in 3x+1</title>
<style>
  body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; max-width: 980px; margin: 2rem auto; padding: 0 1.25rem; color: #0f172a; line-height: 1.6; }}
  h1, h2 {{ line-height: 1.25; }}
  .cards {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 1rem; margin: 1.5rem 0; }}
  .card {{ border: 1px solid #e2e8f0; border-radius: 8px; padding: 1rem 1.25rem; background: #f8fafc; }}
  .card a {{ font-weight: 600; color: #1d4ed8; text-decoration: none; }}
  .card a:hover {{ text-decoration: underline; }}
  .badge {{ display: inline-block; padding: 0.15rem 0.5rem; border-radius: 999px; font-size: 0.78rem; font-weight: 600; }}
  .proved {{ background: #dcfce7; color: #14532d; }}
  .open {{ background: #fef3c7; color: #92400e; }}
  table {{ border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.92rem; }}
  th, td {{ border: 1px solid #e2e8f0; padding: 0.55rem 0.7rem; text-align: left; vertical-align: top; }}
  th {{ background: #f1f5f9; }}
  pre {{ background: #0f172a; color: #f8fafc; padding: 0.85rem 1rem; border-radius: 8px; overflow-x: auto; }}
</style>
</head>
<body>
<h1>When Remainders Are Retained: Structure and Descent in the 3x+1 Process</h1>
<p>Auto-built from <code>main</code> via <code>tools/build_pages.py</code> and <code>docs/governance/THEOREM_DAG.json</code>.
   <span class="badge proved">{n_proved} Proved Nodes (LaTeX + Exact Verifiers)</span>
   <span class="badge open">Universal Termination: Open Target</span></p>

<div class="cards">
  <div class="card">
    <div><a href="Collatz_Residual.pdf">Collatz_Residual.pdf</a></div>
    <p>Master <code>amsart</code> manuscript: Propositions 1&ndash;11, Lemmas 1&ndash;9, Appendices A&ndash;C, 8 pure-vector figures, 24 references.</p>
  </div>
  <div class="card">
    <div><a href="D2_Carrier_Bias_Order_Note.pdf">D2_Carrier_Bias_Order_Note.pdf</a></div>
    <p>Standalone pure-order note: all-base overtake uniqueness, odd/even pair collapse, and oriented <code>b_{{6k+4}} &le; 0</code> reconstruction.</p>
  </div>
  <div class="card">
    <div><a href="https://github.com/TheCosmicPattern/collatz">Source Repository &amp; Verifiers</a></div>
    <p>The repository includes the paper’s exact-integer companion, 22 Python and C verifiers, and issue forms for reporting a counterexample or a failed check.</p>
  </div>
</div>

<h2>Verify Locally in One Command</h2>
<pre>python3 -B -I examples/worked_run_7.py   # follow the orbit of 7 and check all four examples
./verify_all.sh                          # full 5-stage gate (manifest, 22 verifiers, companion, LaTeX)</pre>

<h2>Theorem Dependency Graph (Auto-Generated)</h2>
<p>Each line connects a cited result to the result that uses it. The table gives the domain and hypotheses for each claim. In particular, Proposition C.1 assumes a density bound to infer S. Establishing that bound remains a separate obligation.</p>
{svg}
<details><summary>Read the claims, hypotheses and dependencies</summary>
<table><thead><tr><th>Claim</th><th>Statement name</th><th>Domain and hypotheses</th><th>Uses</th></tr></thead>
<tbody>{"".join(result_rows)}</tbody></table></details>

<h2>Open Targets (<code>THEOREM_DAG.json</code>)</h2>
<p>Each alternative in the last column is one registered route. All claims joined by “and” must hold together for that route to work.</p>
<table>
  <thead><tr><th>Claim</th><th>Status</th><th>Statement</th><th>Routes</th></tr></thead>
  <tbody>{"".join(open_rows)}</tbody>
</table>
</body>
</html>
"""


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--outdir", default="_site", help="output directory for static site")
    args = ap.parse_args()
    dag = json.loads(DAG_PATH.read_text(encoding="utf-8"))
    manuscript = (ROOT / "arxiv_submission" / "Collatz_Residual.tex").read_text(encoding="utf-8")
    errors = dependency_errors(manuscript, dag["nodes"])
    if errors:
        ap.exit(1, "\n".join(errors) + "\n")
    out = Path(args.outdir)
    try:
        page = build_html(dag, manuscript)
    except ValueError as exc:
        ap.exit(1, str(exc) + "\n")
    out.mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(page, encoding="utf-8")
    print(f"Built {out / 'index.html'} ({len(dag['nodes'])} statements with checked manuscript dependencies)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
