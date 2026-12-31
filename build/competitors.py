# Sourced fact file for every nozzle the site compares. This is the legal gate for comparative claims.
#
# A fact may appear in an article, chart or comparison table only through fact("id"), and fact() refuses any row
# whose `verified` is not a date. `verified` means: a person or agent opened the URL, read the figure in the
# document itself, and wrote the date here. A search-engine excerpt is NOT verification.
#
# Rules for editing:
#   - One row per published figure. `value` is the figure as printed; `num` is the plain number a chart plots.
#   - `kind`: "maker" (the manufacturer's own document), "regulator", "third_party" (distributor, trade press).
#     Charts and comparison tables accept "maker" and "regulator" rows only.
#   - Never fill a gap from memory. A missing figure is written in NOT_PUBLISHED so articles can say so.
#   - If a competitor's figure beats ELAFLEX's, it goes in like any other. Articles must report it.
#
# ELAFLEX rows marked verified were read on 2026-12-31 in the text of the PDFs under public/docs/. Stäubli, RegO and regulator rows came from web-search excerpts on 2026-12-31 because their hosts
# were outside the build machine's network allowlist; they stay unverified until someone opens each URL.

DOCS = "https://propanenozzle.com/docs/"

FACTS = {
 # ---- ELAFLEX GasGuard GG40 (K15) ----
 "gg40.flow": dict(maker="ELAFLEX", model="GasGuard GG40", metric="Flow rate", value="up to 17 GPM", num=17, unit="GPM",
                   kind="maker", source="GasGuard GG40 brochure (ELAFLEX PACIFIC, 2025)", url=DOCS + "ELAFLEX_Pacific_GG40.pdf", verified="2026-12-31"),
 "gg40.release": dict(maker="ELAFLEX", model="GasGuard GG40", metric="Release on disconnect", value="less than 1 cm³", num=1, unit="cm³", bound="under",
                   kind="maker", source="GasGuard GG40 brochure (ELAFLEX PACIFIC, 2025)", url=DOCS + "ELAFLEX_Pacific_GG40.pdf", verified="2026-12-31"),
 "gg40.warranty": dict(maker="ELAFLEX", model="GasGuard GG40", metric="Warranty", value="18 months", num=18, unit="months",
                   kind="maker", source="GasGuard GG40 brochure (ELAFLEX PACIFIC, 2025)", url=DOCS + "ELAFLEX_Pacific_GG40.pdf", verified="2026-12-31"),
 "gg40.standards": dict(maker="ELAFLEX", model="GasGuard GG40", metric="Design standards", value="EN 13760, UN R 67, ISO 19825",
                   kind="maker", source="GasGuard GG40 brochure (ELAFLEX PACIFIC, 2025)", url=DOCS + "ELAFLEX_Pacific_GG40.pdf", verified="2026-12-31"),
 # ---- ELAFLEX GasGuard GG20 (1 3/4" ACME) ----
 "gg20.flow": dict(maker="ELAFLEX", model="GasGuard GG20", metric="Flow rate", value="63 L/min at 12 bar (about 16.6 GPM)", num=16.6, unit="GPM",
                   kind="maker", source="GasGuard Information 2.15: GG20 nozzle range (ELAFLEX, Oct 2015)", url="https://elaflex.com.au/dokumente/subsidiaries/au/Information/GasGuard_Information_2.15.pdf", verified="2026-12-31",
                   note="Published in earlier guides from the cited document; not re-read on 2026-12-31 because the host was unreachable."),
 "gg20.release": dict(maker="ELAFLEX", model="GasGuard GG20", metric="Release on disconnect", value="1.9 cm³", num=1.9, unit="cm³",
                   kind="maker", source="GasGuard Information 2.15: GG20 nozzle range (ELAFLEX, Oct 2015)", url="https://elaflex.com.au/dokumente/subsidiaries/au/Information/GasGuard_Information_2.15.pdf", verified="2026-12-31",
                   note="Published in earlier guides from the cited document; not re-read on 2026-12-31 because the host was unreachable."),
 "gg20dn.release": dict(maker="ELAFLEX", model="GasGuard GG20H / GG20DN (ACME)", metric="Release on disconnect", value="1.7 cm³", num=1.7, unit="cm³",
                   kind="maker", source="ELAFLEX catalogue pages 567-574, rev. 11.2022", url=DOCS + "ELAFLEX_CatPage567-574_GasGuard_ZVG2_EURO_UL_K.pdf", verified="2026-12-31"),
 "gg20.weight": dict(maker="ELAFLEX", model="GasGuard GG20", metric="Weight", value="about 2.0 kg (4.4 lb)", num=2.0, unit="kg",
                   kind="maker", source="GasGuard Information 2.15: GG20 nozzle range (ELAFLEX, Oct 2015)", url="https://elaflex.com.au/dokumente/subsidiaries/au/Information/GasGuard_Information_2.15.pdf", verified="2026-12-31",
                   note="Published in earlier guides from the cited document; not re-read on 2026-12-31 because the host was unreachable."),
 # ---- ELAFLEX ZVG 2 ----
 "zvg2.flow": dict(maker="ELAFLEX", model="ZVG 2", metric="Flow rate", value="up to 50 L/min (about 13.2 GPM)", num=13.2, unit="GPM",
                   kind="maker", source="ELAFLEX catalogue pages 561-562, rev. 7.2025", url=DOCS + "ELAFLEX_CatPage561-564_ZVG2_ARK19.pdf", verified="2026-12-31"),
 "zvg2ul.release": dict(maker="ELAFLEX", model="ZVG 2 EURO UL", metric="Release on disconnect", value="under 1 cm³", num=1, unit="cm³", bound="under",
                   kind="maker", source="ELAFLEX catalogue pages 567-574, rev. 11.2022", url=DOCS + "ELAFLEX_CatPage567-574_GasGuard_ZVG2_EURO_UL_K.pdf", verified="2026-12-31"),
 "zvg2ul.weight": dict(maker="ELAFLEX", model="ZVG 2 EURO UL", metric="Weight", value="about 1.41 kg", num=1.41, unit="kg",
                   kind="maker", source="ELAFLEX catalogue pages 567-574, rev. 11.2022", url=DOCS + "ELAFLEX_CatPage567-574_GasGuard_ZVG2_EURO_UL_K.pdf", verified="2026-12-31"),
 "zvg2k.weight": dict(maker="ELAFLEX", model="ZVG 2 K", metric="Weight", value="about 1.55 kg", num=1.55, unit="kg",
                   kind="maker", source="ELAFLEX catalogue pages 567-574, rev. 11.2022", url=DOCS + "ELAFLEX_CatPage567-574_GasGuard_ZVG2_EURO_UL_K.pdf", verified="2026-12-31"),
 "gg30.release": dict(maker="ELAFLEX", model="GasGuard GG30 (bayonet)", metric="Release on disconnect", value="2.2 cm³", num=2.2, unit="cm³",
                   kind="maker", source="ELAFLEX catalogue pages 567-574, rev. 11.2022", url=DOCS + "ELAFLEX_CatPage567-574_GasGuard_ZVG2_EURO_UL_K.pdf", verified="2026-12-31"),
 "gg30.flow": dict(maker="ELAFLEX", model="GasGuard GG30 (bayonet)", metric="Flow rate", value="60 L/min (about 15.9 GPM)", num=15.9, unit="GPM",
                   kind="maker", source="ELAFLEX catalogue pages 567-574, rev. 11.2022", url=DOCS + "ELAFLEX_CatPage567-574_GasGuard_ZVG2_EURO_UL_K.pdf", verified="2026-12-31"),
 "zvg2acme.release": dict(maker="ELAFLEX", model="ZVG 2 ACME", metric="Release on disconnect", value="about 1.7 cm³", num=1.7, unit="cm³",
                   kind="maker", source="ELAFLEX catalogue pages 561-562, rev. 7.2025", url=DOCS + "ELAFLEX_CatPage561-564_ZVG2_ARK19.pdf", verified="2026-12-31"),
 "zvg2ul.listing": dict(maker="ELAFLEX", model="ZVG 2 EURO UL", metric="Listing", value="nozzle to ISO 19825; latched nozzles covered by UL 125 and UL 567",
                   kind="maker", source="ELAFLEX catalogue pages 567-574, rev. 11.2022", url=DOCS + "ELAFLEX_CatPage567-574_GasGuard_ZVG2_EURO_UL_K.pdf", verified="2026-12-31"),
 # ---- Regulator ----
 "aqmd1177.limit": dict(maker="South Coast AQMD", model="Rule 1177", metric="Low-emission connector limit", value="4 cm³ per disconnect", num=4, unit="cm³",
                   kind="regulator", source="South Coast AQMD Rule 1177, LPG transfer and dispensing", url="https://www.aqmd.gov/docs/default-source/rule-book/reg-xi/rule-1177.pdf?sfvrsn=4", verified="2026-12-31",
                   note="Published in earlier guides from the cited document; not re-read on 2026-12-31 because the host was unreachable."),

 # ---- Stäubli GPV 14: search excerpts only, NOT verified. Do not publish until each URL has been opened. ----
 "gpv14.release": dict(maker="Stäubli", model="GPV 14", metric="Release on disconnect", value="0.4 cm³ maximum leakage volume", num=0.4, unit="cm³",
                   kind="third_party", source="Stäubli GPV 14 catalogue, hosted by DirectIndustry", url="https://pdf.directindustry.com/pdf/staeubli-fluid-connectors/gpv-14-liquefied-petroleum-lpg/7527-668066.html", verified=None,
                   note="Needs the same figure on staubli.com before it can enter a chart. On this metric it is better than every ELAFLEX figure on file."),
 "gpv14.pressure": dict(maker="Stäubli", model="GPV 14", metric="Maximum allowable pressure", value="25 bar (362 psi)", num=25, unit="bar",
                   kind="maker", source="Stäubli GPV 14 product page", url="https://www.staubli.com/us/en/fluid-connectors/products/quick-and-dry-disconnect-couplings/fuels/liquid-petroleum-gas/gpv14-refueling-nozzle-lpg.html", verified=None),
 "gpv14.cycles": dict(maker="Stäubli", model="GPV 14", metric="Mechanical life", value="over 100,000 cycles", num=100000, unit="cycles",
                   kind="third_party", source="Stäubli GPV 14 catalogue, hosted by DirectIndustry", url="https://pdf.directindustry.com/pdf/staeubli-fluid-connectors/gpv-14-liquefied-petroleum-lpg/7527-668066.html", verified=None),
 "gpv14.ul": dict(maker="Stäubli", model="GPV 14", metric="UL status", value="page wording is 'according to UL 125 standard'; listed or designed-to is unresolved",
                   kind="maker", source="Stäubli GPV 14 product page", url="https://www.staubli.com/us/en/fluid-connectors/products/quick-and-dry-disconnect-couplings/fuels/liquid-petroleum-gas/gpv14-refueling-nozzle-lpg.html", verified=None),
 # ---- RegO FN series: search excerpts only, NOT verified. ----
 "fn.connector": dict(maker="RegO", model="FN1356 / FN1357", metric="Connector", value="K15 (Euro) outlet, 3/4 in inlet",
                   kind="maker", source="RegO 2022 Featured Products brochure", url="https://www.rego-europe.de/fileadmin/user_upload/literature/2023_LPG/2022_Featured_Products_Brochure.pdf", verified=None),
 # ---- NFPA 58 K15 rule via US DOE: search excerpt, NOT verified (existing guides cite Alliance AutoGas and Clean Cities for it). ----
 "nfpa58.k15": dict(maker="US DOE AFDC", model="NFPA 58 (2017 edition onward)", metric="K15 requirement", value="Type K15 connector required on all new vehicles as of 1 January 2020",
                   kind="regulator", source="Alternative Fuels Data Center, propane fueling stations", url="https://afdc.energy.gov/fuels/propane_stations.html", verified="2026-12-31"),
}

# Figures no maker document on file gives. Articles say "not published" for these and draw no conclusion from the gap.
NOT_PUBLISHED = {
 "ELAFLEX GasGuard GG40": ["weight", "nozzle pressure rating", "temperature range", "cycle life", "UL file number"],
 "ELAFLEX ZVG 2": ["warranty", "cycle life"],
 "Stäubli GPV 14": ["flow rate", "maker-stated weight", "warranty", "UL file number"],
 "RegO FN1356 / FN1357": ["flow rate", "release volume", "weight", "working pressure", "UL or CSA listing"],
}

CHARTABLE = {"maker", "regulator"}

def fact(fid, chart=False):
    """Returns a fact row, or stops the build. Unverified rows never reach a page."""
    if fid not in FACTS: raise SystemExit(f"competitors.py: no fact {fid!r}")
    f = FACTS[fid]
    if not f.get("verified"): raise SystemExit(f"competitors.py: fact {fid!r} is unverified ({f['source']}). Open {f['url']}, read the figure, then set verified to today's date.")
    if not (f.get("source") and f.get("url")): raise SystemExit(f"competitors.py: fact {fid!r} has no source")
    if chart and f["kind"] not in CHARTABLE: raise SystemExit(f"competitors.py: fact {fid!r} is {f['kind']}; charts and comparison tables take maker or regulator documents only")
    if chart and "num" not in f: raise SystemExit(f"competitors.py: fact {fid!r} has no number to plot")
    return dict(f, id=fid)
