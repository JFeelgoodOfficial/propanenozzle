# Charts for articles: inline SVG drawn at build time, with the same data as a table underneath and a source line.
# No JavaScript and no chart library, so the figure is in the HTML that search engines and AI crawlers read.
# Every bar comes from competitors.fact(id, chart=True): an unverified or unsourced figure stops the build.
import html
from competitors import fact

def _e(s): return html.escape(str(s))

def bar_chart(title, fact_ids, note="", lower_is_better=False, limit=None):
    """Horizontal bars, one per fact. All facts must share a unit. `limit` is an optional fact id drawn as a reference line."""
    rows = [fact(i, chart=True) for i in fact_ids]
    lim = fact(limit, chart=True) if limit else None
    units = {r["unit"] for r in rows} | ({lim["unit"]} if lim else set())
    if len(units) != 1: raise SystemExit(f"chart {title!r}: mixed units {sorted(units)}")
    unit = units.pop()
    top = max([r["num"] for r in rows] + ([lim["num"]] if lim else [])) * 1.02
    out = [f'<div class="bars" role="img" aria-label="{_e(title)}. Data in the table below.">']
    for r in rows:
        cls = ("bar ela" if r["maker"] == "ELAFLEX" else "bar ref" if r["kind"] == "regulator" else "bar other") + (" bound" if r.get("bound") else "")
        label = ("< " if r.get("bound") == "under" else "") + f'{r["num"]:g} {unit}'
        out.append(f'<div class="row"><span class="lab">{_e(r["model"])}</span><span class="track"><span class="{cls}" style="width:{100*r["num"]/top:.1f}%"></span>'
                   + (f'<span class="limit" style="left:{100*lim["num"]/top:.1f}%"></span>' if lim else "") + f'</span><span class="val">{_e(label)}</span></div>')
    if lim: out.append(f'<p class="limlab">Dashed line: {_e(lim["maker"])} {_e(lim["model"])} limit, {lim["num"]:g} {unit}</p>')
    out.append('</div>')
    allrows = rows + ([lim] if lim else [])
    table = ('<table class="chartdata"><thead><tr><th>Nozzle or rule</th><th>Published figure</th><th>Source</th></tr></thead><tbody>'
             + "".join(f'<tr><th>{_e(r["maker"])} {_e(r["model"])}</th><td>{_e(r["value"])}</td><td><a href="{_e(_local(r["url"]))}" rel="noopener">{_e(r["source"])}</a></td></tr>' for r in allrows)
             + "</tbody></table>")
    better = "Lower is better. " if lower_is_better else ""
    hatched = "Pale, dashed bars are upper bounds: the maker publishes \"less than\" the value shown, not a measured figure. " if any(r.get("bound") for r in rows) else ""
    cap = f'<figcaption><strong>{_e(title)}, {_e(unit)}</strong> {better}{hatched}{_e(note)} Figures are the makers\' own published numbers, not our measurements.</figcaption>'
    return f'<figure class="chart">{cap}{"".join(out)}{table}</figure>'

def _local(u):
    return u[len("https://propanenozzle.com"):] if u.startswith("https://propanenozzle.com/") else u

def fact_table(title, fact_ids):
    """A sourced table for facts that are words, not numbers. Columns every row shares are stated once, not repeated."""
    rows = [fact(i) for i in fact_ids]
    one_model = len({(r["maker"], r["model"]) for r in rows}) == 1
    one_src = len({r["url"] for r in rows}) == 1
    link = lambda r: f'<a href="{_e(_local(r["url"]))}" rel="noopener">{_e(r["source"])}</a>'
    head = ("" if one_model else "<th>Nozzle</th>") + "<th>What</th><th>Published</th>" + ("" if one_src else "<th>Source</th>")
    body = "".join("<tr>" + ("" if one_model else f'<th>{_e(r["maker"])} {_e(r["model"])}</th>') + f'<th>{_e(r["metric"])}</th><td>{_e(r["value"])}</td>' + ("" if one_src else f"<td>{link(r)}</td>") + "</tr>" for r in rows)
    return (f'<table class="chartdata"><caption>{_e(title)}</caption><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>'
            + (f'<p class="meta">Source: {link(rows[0])}</p>' if one_src else ""))
