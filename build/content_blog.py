# News articles. One dict per article; build.py publishes those whose `date` is today or earlier (UTC) and holds
# the rest, so a queue of dated articles releases itself one every three days.
#
# Editorial rules, enforced where the build can enforce them:
#   - Every figure comes from build/competitors.py through a chart or fact table token, or from a guide already
#     on the site with its source listed in `sources`. No number from memory.
#   - A statement of fact about another maker's product needs a verified row in competitors.py. Until then the
#     article lists that row in `needs` and stays a draft: the build skips it and says which fact blocks it.
#   - Opinion goes in <p class="view">, which the page labels "Our view". Facts stay outside it.
#   - Where another maker's published figure is better than ELAFLEX's, say so.
#   - One article, one question. `question` is the search or AI query it answers; no two articles share one.
#
# Tokens in `body`:  [[chart:NAME]] and [[table:NAME]] are filled from CHARTS / TABLES below.
from charts import bar_chart, fact_table

CHARTS = {
 "flow": lambda: bar_chart("Published flow rate of ELAFLEX vehicle nozzles", ["gg40.flow", "gg20.flow", "gg30.flow", "zvg2.flow"],
                           note="ELAFLEX publishes the GG20, GG30 and ZVG 2 figures in litres per minute; converted at 3.785 L per US gallon."),
 "release": lambda: bar_chart("Gas released each time the nozzle comes off", ["gg40.release", "zvg2ul.release", "gg20dn.release", "zvg2acme.release", "gg20.release", "gg30.release"],
                           note="Push-on nozzles at the top, screw-on ACME in the middle, bayonet at the bottom.", lower_is_better=True, limit="aqmd1177.limit"),
 "zvgweight": lambda: bar_chart("Weight of the two UL-market ZVG 2 push-on nozzles", ["zvg2ul.weight", "zvg2k.weight"],
                           note="ELAFLEX has not published a weight for the GG40, so it is not on this chart."),
}
TABLES = {
 "gg40": lambda: fact_table("What ELAFLEX publishes about the GG40", ["gg40.flow", "gg40.release", "gg40.standards", "gg40.warranty"]),
 "k15pair": lambda: fact_table("ELAFLEX's two push-on nozzles for K15 fill valves", ["gg40.flow", "zvg2.flow", "gg40.release", "zvg2ul.release", "zvg2ul.weight", "zvg2ul.listing", "gg40.standards"]),
}

POSTS = [
 dict(slug="why-the-gg40-is-the-k15-nozzle-to-beat", date="2026-12-31", topic="GG40",
  title="Why we think the GasGuard GG40 is the K15 nozzle to beat",
  nav="GG40: the K15 nozzle to beat",
  question="Is the ELAFLEX GasGuard GG40 a good K15 propane nozzle?",
  desc="ELAFLEX publishes 17 GPM and under 1 cm³ released per disconnect for the GasGuard GG40. What those figures mean, what is still unpublished, and why we rate it first.",
  summary="The GasGuard GG40 is ELAFLEX's push-on nozzle for K15 quick-connect fill valves. ELAFLEX publishes a flow rate of up to 17 GPM, less than 1 cm³ of gas released at disconnect, a lever lighter than its ACME nozzles and an 18-month warranty. It has not published the nozzle's weight or pressure rating. We rate it the K15 nozzle to beat on the strength of the published figures and the maker's record; that is our opinion, and the figures are below so you can form your own.",
  body="""<p>Every propane autogas vehicle built or converted in the US since 1 January 2020 carries a K15 quick-connect fill valve, a change the industry traces to NFPA 58. A K15 valve takes a push-on nozzle. ELAFLEX's answer for the US and Canadian market is the GasGuard GG40, announced in its 2025 ELAFLEX PACIFIC brochure.</p>
<h2>What ELAFLEX puts in writing</h2>
<p>The brochure is one page, and four of its lines carry numbers or standards a buyer can hold the maker to.</p>
[[table:gg40]]
<p>Two more lines are comparative but unquantified: a lever effort "lower than the GasGuard ACME nozzles", and a design described as light and built for a longer lifetime. ELAFLEX gives no kilograms and no cycle count for either. Both latched and unlatched versions are described as UL approved.</p>
<h2>How 17 GPM sits against ELAFLEX's other nozzles</h2>
[[chart:flow]]
<p>The GG40's figure is the highest ELAFLEX publishes for a vehicle nozzle. The ZVG 2, its European workhorse, is rated to 50 L/min. A faster nozzle only fills faster if the pump, meter and hose upstream can deliver the flow, so read this as headroom, not as a promised fill time.</p>
<h2>What is still missing</h2>
<p>ELAFLEX has not published the GG40's weight, its pressure rating, its temperature range or a service interval in the documents we hold. A specifier who needs those for an approval file should ask for the current data sheet. We will add each figure here when a document carries it.</p>
<p class="view">We rate the GG40 first among K15 nozzles. The reasons are the published flow and release figures, a lever ELAFLEX says is lighter than its own ACME range, and the fact that it drops into the NB-GG boot and ARK 19.3 pull-away that GasGuard sites already use. We have not bench-tested it against any other maker's nozzle, and no maker publishes a head-to-head test. Our ranking is a judgment from documents.</p>""",
  faqs=[("What flow rate does the GasGuard GG40 have?", "ELAFLEX publishes a flow rate of up to 17 GPM for the GG40 in its 2025 brochure."),
        ("How much gas does the GG40 release when disconnected?", "Less than 1 cm³ per disconnect, according to ELAFLEX's GG40 brochure."),
        ("Has ELAFLEX published the GG40's weight?", "No. The brochure calls it light weight but gives no figure, and no ELAFLEX document we hold states one.")],
  sources=["gg40br", "gg40news", "aag", "cat561", "cat567"]),

 dict(slug="gas-released-at-disconnect-push-on-vs-acme-vs-bayonet", date="2027-01-03", topic="Emissions",
  title="Push-on, screw-on or bayonet: how much propane escapes each time the nozzle comes off",
  nav="Gas released at disconnect",
  question="How much propane does an autogas nozzle release when you disconnect it?",
  desc="ELAFLEX's own catalogue figures for gas released at disconnect, by connector type: under 1 cm³ for push-on K15 nozzles, 1.7 to 1.9 cm³ for ACME, 2.2 cm³ for bayonet.",
  summary="By ELAFLEX's published figures, its push-on nozzles (GasGuard GG40 and ZVG 2 EURO UL) release less than 1 cm³ of gas per disconnect, its screw-on ACME nozzles 1.7 to 1.9 cm³, and its bayonet GG30 2.2 cm³. All sit under the 4 cm³ ceiling in South Coast AQMD Rule 1177. The connector type, more than the nozzle body, sets the number.",
  body="""<p>Every LPG nozzle traps a little liquid between its seal and the vehicle's fill valve. When the nozzle comes off, that liquid flashes to gas. Makers publish the trapped volume in cubic centimetres, and it is one of the few nozzle figures that can be compared line for line.</p>
[[chart:release]]
<h2>The connector sets the number</h2>
<p>ELAFLEX builds nozzles for three connector families, and its catalogue shows the release volume moving with the connector. The screw-on ACME nozzles, GasGuard and ZVG 2 alike, sit at 1.7 to 1.9 cm³. The bayonet GG30 is higher at 2.2 cm³. The two push-on nozzles for K15 and EURO valves are both stated as less than 1 cm³.</p>
<p>Read the top two bars with care. "Less than 1 cm³" is an upper bound. ELAFLEX does not say whether the GG40 releases 0.9 or 0.3, so the chart cannot rank the GG40 against the ZVG 2 EURO UL, and it cannot rank either against another maker's nozzle that publishes an exact figure below 1.</p>
<h2>Against the one published limit</h2>
<p>South Coast AQMD Rule 1177, which covers LPG transfer in the Los Angeles basin, defines a low emission connector as one designed to release at most 4 cubic centimetres of LPG when disconnected. Every ELAFLEX figure on the chart is under that line: the bayonet GG30 at a little over half of it, the push-on nozzles at under a quarter. The rule sets a ceiling for one air district. It is not a national requirement, and being under it says nothing about how a nozzle compares with another maker's.</p>
<h2>What it adds up to</h2>
<p>A school bus depot that makes 60 fills a day disconnects about 15,000 times in a 250-day year. At 1.7 cm³ that is roughly 25 litres of liquid propane released at the nozzle; at a bound of 1 cm³ it is under 15. Neither is a large volume. The operator's interest is as much the hand next to the fill valve as the air permit.</p>
<p class="view">For a fleet moving from ACME to K15 vehicles, the release figure is a real improvement that comes with the connector, and ELAFLEX's push-on nozzles deliver it. We would like ELAFLEX to publish a measured value in place of the bound. Until it does, a buyer comparing K15 nozzles across makers should ask each one for the tested figure and the test standard.</p>""",
  faqs=[("How much gas does a K15 push-on nozzle release at disconnect?", "ELAFLEX publishes less than 1 cm³ for both the GasGuard GG40 and the ZVG 2 EURO UL."),
        ("How much does an ACME propane nozzle release at disconnect?", "ELAFLEX's catalogue gives about 1.7 cm³ for the GasGuard GG20H and GG20DN and for the ZVG 2 ACME."),
        ("Is less than 1 cm³ a measured figure?", "No. It is an upper bound published by the maker, so it cannot be ranked against an exact figure below 1 cm³.")],
  sources=["gg40br", "cat567", "cat561", "info215", "r1177"]),

 dict(slug="zvg-2-euro-ul-vs-gasguard-gg40", date="2027-01-06", topic="ZVG 2",
  title="ZVG 2 EURO UL or GasGuard GG40: ELAFLEX's two push-on nozzles compared",
  nav="ZVG 2 EURO UL vs GG40",
  question="What is the difference between the ELAFLEX ZVG 2 EURO UL and the GasGuard GG40?",
  desc="ELAFLEX makes two push-on LPG nozzles to ISO 19825: the ZVG 2 EURO UL and the GasGuard GG40. Published flow, release volume, weight and listings side by side.",
  summary="Both are ELAFLEX push-on nozzles built to ISO 19825. The GasGuard GG40 is the newer one, designed for the US and Canadian K15 market with a published flow of up to 17 GPM. The ZVG 2 EURO UL comes from ELAFLEX's modular European ZVG 2 range, rated to 50 L/min (about 13.2 GPM) and weighing about 1.41 kg. Both state less than 1 cm³ released at disconnect.",
  body="""<p>ELAFLEX is unusual in having two nozzles for the same push-on valve. The ZVG 2 is its long-running modular nozzle: one body, with ACME, DISH and EURO couplings that swap on the front. The ZVG 2 EURO UL is the version of that nozzle listed for North America. The GasGuard GG40 arrived in 2025 from ELAFLEX PACIFIC, the arm that builds the GasGuard ACME nozzles US dispensers already carry.</p>
[[table:k15pair]]
<h2>Where they differ on paper</h2>
<p>Flow is the clearest gap: 17 GPM published for the GG40 against 13.2 GPM for the ZVG 2. Release volume is stated the same way for both, as an upper bound of 1 cm³.</p>
<p>Weight can only be given for one side. ELAFLEX publishes about 1.41 kg for the ZVG 2 EURO UL and about 1.55 kg for the ZVG 2 K, a second push-on variant. It publishes no weight for the GG40.</p>
[[chart:zvgweight]]
<h2>Where they differ at the dispenser</h2>
<p>The GG40 hangs in the NB-GG boot used by GasGuard ACME nozzles, so a site converting a GG20 hose to K15 keeps its boot. The ZVG 2 uses the NB-ZVG boot. Both take ELAFLEX's LPG 16 hose and an ARK 19 safety break.</p>
<p class="view">Each is the best-documented nozzle of its kind, and that is why this site covers them together. For a US site already fitted with GasGuard hardware we would pick the GG40: more flow on paper and no boot change. The ZVG 2's case is its history. It has been in ELAFLEX's catalogue for years, its spare parts are listed part by part on catalogue page 562, and its weight is known. A buyer who values a long published record over the newest design has a reasonable argument for it.</p>""",
  faqs=[("Do the ZVG 2 EURO UL and the GG40 fit the same vehicle valve?", "ELAFLEX describes both as push-on nozzles to ISO 19825. Confirm the fit for your vehicles with the current ELAFLEX data sheet."),
        ("Which flows faster, the GG40 or the ZVG 2?", "On published figures the GG40: up to 17 GPM, against up to 50 L/min (about 13.2 GPM) for the ZVG 2."),
        ("How much does the ZVG 2 EURO UL weigh?", "About 1.41 kg according to ELAFLEX's catalogue. ELAFLEX has not published a weight for the GG40.")],
  sources=["gg40br", "cat567", "cat561"]),

 dict(slug="gg40-warranty-and-maintenance-what-elaflex-says", date="2027-01-09", topic="GG40",
  title="18 months and 'simple to repair': reading the GG40's warranty and maintenance claims",
  nav="GG40 warranty and maintenance",
  question="What is the warranty on the ELAFLEX GasGuard GG40 and how much maintenance does it need?",
  desc="ELAFLEX gives the GasGuard GG40 an 18-month warranty and calls it low maintenance. What is published, and what an owner still has to ask for.",
  summary="ELAFLEX states an 18-month manufacturer's warranty for the GasGuard GG40 and describes it as low maintenance and simple to repair. It has not yet published a GG40 inspection schedule or seal-kit part number in the documents we hold. Until it does, the GG1 and GG20 manual shows the routine ELAFLEX expects of a GasGuard owner: a daily visual check, a full inspection every 6 to 12 months, and new seals every 24 months.",
  body="""<p>A nozzle's purchase price is paid once. Seals, downtime and a technician's hour are paid for as long as it hangs on the dispenser. ELAFLEX's GG40 brochure makes three claims about that second cost.</p>
[[table:gg40]]
<p>Beside the warranty line, the brochure says "low maintenance, simple to repair = low running cost" and "robust design for longer lifetime". Those are the maker's words. They are not figures, and the brochure attaches no interval or cycle count to them.</p>
<h2>What the GasGuard record suggests</h2>
<p>ELAFLEX PACIFIC has published a full service routine for its older GasGuard ACME nozzles. The GG1 and GG20 manual sets three levels of care: a daily visual check by trained staff, a full inspection every 6 to 12 months with a leak test, and a complete seal kit every 24 months. A separate repair manual breaks the GG20 into named assemblies with torque and test pressures.</p>
<p>That does not tell us the GG40's intervals. It does show how this maker documents a nozzle once it has been in the field, and it is the reason we expect a GG40 service manual to follow.</p>
<h2>What to ask before you rely on it</h2>
<p>Ask the supplier for the GG40 service manual and seal-kit number, the warranty terms in full (what starts the 18 months, and what voids it), and whether repairs may be done in-house or only by a service centre.</p>
<p class="view">Eighteen months is a plain, checkable promise, and we give ELAFLEX credit for printing it on the brochure. We would not call any nozzle the lowest-cost to own on the strength of an adjective. When ELAFLEX publishes the GG40's service schedule we will set it beside the GG20's and report the difference.</p>""",
  faqs=[("How long is the GasGuard GG40 warranty?", "18 months, manufacturer's, according to ELAFLEX's 2025 GG40 brochure."),
        ("Is there a GG40 service manual?", "ELAFLEX had not published one in the documents this site holds as of December 2026. Ask your supplier for the current manual."),
        ("How often are GasGuard ACME nozzles serviced?", "ELAFLEX's GG1 and GG20 manual sets a daily visual check, a full inspection every 6 to 12 months, and a seal kit every 24 months.")],
  sources=["gg40br", "manual", "rm"]),

 dict(slug="the-hose-kit-behind-the-nozzle-ark-19-lpg-16", date="2027-01-12", topic="Hose kits",
  title="The nozzle is a third of it: the ELAFLEX pull-away and hose behind a GG40",
  nav="Pull-away and hose behind the GG40",
  question="What hose and pull-away go with an ELAFLEX GG40 nozzle?",
  desc="ELAFLEX pairs the GasGuard GG40 with its ARK 19.3 pull-away and LPG 16 S hose. The published ratings for each, and why the set matters as much as the nozzle.",
  summary="ELAFLEX presents the GG40 as one part of a set: the nozzle, the ARK 19.3 pull-away and LPG 16 S hose. The ARK 19 separates at an axial pull of 200 to 500 N, seals both halves and pushes back together by hand. LPG 16 S hose is rated 25 bar working pressure with burst above 100 bar. A drive-off tests the pull-away and the hose, not the nozzle.",
  body="""<p>Ask a dispenser technician what fails on a propane island and the nozzle is rarely first. The hose is driven over. A bus pulls away still connected. ELAFLEX's GG40 brochure shows the nozzle with two other parts for that reason: the ARK 19.3 pull-away and LPG 16 S hose.</p>
<h2>The pull-away</h2>
<p>The ARK 19 is a DN 19 safety break. ELAFLEX's catalogue states that it separates at an axial pull of 200 to 500 N in line with EN 14678-1, closes both halves automatically, and can be pushed back together under pressure without tools. It is rated 25 bar working pressure for flows up to 50 L/min, and weighs about 1.05 kg. The ARK 19.3 is the version with ¾" NPT female threads.</p>
<p>Reconnecting by hand is the detail an operator notices. A pull-away that needs a replacement part after every drive-off takes the hose out of service until the part arrives.</p>
<h2>The hose</h2>
<p>LPG 16 S has a 16 mm bore and is rated 25 bar working pressure, 40 bar test pressure and more than 100 bar burst, with an 80 mm bend radius, from -30 °C to +70 °C. LPG 16, the cold-region type, goes to -40 °C. ELAFLEX states that its LPG hose assemblies for the US and Canada are certified to UL 21 and CSA 8.1.</p>
<h2>One limit to notice</h2>
<p>The GG40 is published at up to 17 GPM, about 64 L/min. The ARK 19 is rated for flows up to 50 L/min. ELAFLEX sells the two together, so it evidently accepts the pairing, but the catalogue figure for the pull-away is the lower of the two. A specifier designing for the GG40's full flow should ask ELAFLEX which figure governs the set.</p>
<p class="view">One maker's nozzle, pull-away and hose, tested as a set and documented in one catalogue, is the strongest practical argument for ELAFLEX. A site that mixes makers has three documents to reconcile and three suppliers to call after a drive-off. The flow mismatch above is the kind of question a single-maker set should be able to answer in one phone call, and we would put it to ELAFLEX before signing off a design.</p>""",
  faqs=[("What pull-away does ELAFLEX pair with the GG40?", "The ARK 19.3, the ¾\" NPT version of its ARK 19 safety break."),
        ("At what force does the ARK 19 separate?", "At an axial pull of 200 to 500 N, in line with EN 14678-1, according to ELAFLEX's catalogue."),
        ("What pressure is LPG 16 S hose rated for?", "25 bar working pressure, 40 bar test pressure, burst above 100 bar.")],
  sources=["gg40br", "cat563", "cat116", "lpgul", "ark19"]),

 # Draft: blocked until the listed competitor facts are verified in build/competitors.py.
 dict(slug="gg40-vs-staubli-gpv-14-vs-rego-fn-published-figures", date="2027-01-15", topic="Comparison",
  needs=["gpv14.release", "gpv14.pressure", "fn.connector"],
  title="GG40, Stäubli GPV 14 and RegO FN: what each maker publishes, and what none of them does",
  nav="GG40 vs GPV 14 vs RegO FN",
  question="How does the ELAFLEX GG40 compare with the Stäubli GPV 14 and RegO FN K15 nozzles?",
  desc="The published figures for three K15 propane nozzles side by side, with the gaps marked.",
  summary="Draft. Not publishable until the Stäubli and RegO figures have been read in the makers' own documents.",
  body="""<p>Draft outline. Publish only after every figure below has a verified row in competitors.py.</p>
<p>Planned content: one table of maker-published figures for the three nozzles, with "not published" where a maker gives none. Stäubli's catalogue is reported to state 0.4 cm³ maximum leakage, which is lower than ELAFLEX's "less than 1 cm³" bound; if that is confirmed, the article says so in the first paragraph. RegO is reported to publish almost no numeric data for the FN series; the article says that too and draws no conclusion from the gap.</p>""",
  faqs=[], sources=["gg40br"]),
]
