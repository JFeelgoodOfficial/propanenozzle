# News articles. One dict per article; build.py publishes those whose `date` is today or earlier (UTC) and holds
# the rest, so a queue of dated articles releases itself one every three days.
#
# Editorial rules, enforced where the build can enforce them:
#   - Every figure comes from build/facts.py through a chart or fact table token, or from a guide already
#     on the site with its source listed in `sources`. No number from memory.
#   - ELAFLEX nozzles and related parts only. Do not name or allude to other nozzle makers.
#   - No rankings or recommendations. The site reports what makers publish; it does not say which nozzle is best.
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
 dict(slug="what-elaflex-publishes-about-the-gasguard-gg40", date="2026-12-31", topic="GG40",
  title="What ELAFLEX publishes about the GasGuard GG40, and what it leaves out",
  nav="GG40: the published figures",
  question="What are the published specifications of the ELAFLEX GasGuard GG40?",
  desc="ELAFLEX publishes 17 GPM and under 1 cm³ released per disconnect for the GasGuard GG40. What those figures mean and what is still unpublished.",
  summary="The GasGuard GG40 is ELAFLEX's push-on nozzle for K15 quick-connect fill valves. ELAFLEX publishes a flow rate of up to 17 GPM, less than 1 cm³ of gas released at disconnect, a lever lighter than its ACME nozzles and an 18-month warranty. It has not published the nozzle's weight or pressure rating.",
  body="""<p>Every propane autogas vehicle built or converted in the US since 1 January 2020 carries a K15 quick-connect fill valve, a change the industry traces to NFPA 58. A K15 valve takes a push-on nozzle. ELAFLEX's answer for the US and Canadian market is the GasGuard GG40, announced in its 2025 ELAFLEX PACIFIC brochure.</p>
<h2>What ELAFLEX puts in writing</h2>
<p>The brochure is one page, and four of its lines carry numbers or standards a buyer can hold the maker to.</p>
[[table:gg40]]
<p>Two more lines are comparative but unquantified: a lever effort "lower than the GasGuard ACME nozzles", and a design described as light and built for a longer lifetime. ELAFLEX gives no kilograms and no cycle count for either. Both latched and unlatched versions are described as UL approved.</p>
<h2>How 17 GPM sits against ELAFLEX's other nozzles</h2>
[[chart:flow]]
<p>The GG40's figure is the highest ELAFLEX publishes for a vehicle nozzle. The ZVG 2, its European workhorse, is rated to 50 L/min. A faster nozzle only fills faster if the pump, meter and hose upstream can deliver the flow, so read this as headroom, not as a promised fill time.</p>
<h2>What is still missing</h2>
<p>ELAFLEX has not published the GG40's weight, its pressure rating, its temperature range or a service interval in the documents we hold. A specifier who needs those for an approval file should ask for the current data sheet. We will add each figure here when a document carries it.</p>""",
  faqs=[("What flow rate does the GasGuard GG40 have?", "ELAFLEX publishes a flow rate of up to 17 GPM for the GG40 in its 2025 brochure."),
        ("How much gas does the GG40 release when disconnected?", "Less than 1 cm³ per disconnect, according to ELAFLEX's GG40 brochure."),
        ("Has ELAFLEX published the GG40's weight?", "No. The brochure calls it light weight but gives no figure, and no ELAFLEX document we hold states one.")],
  sources=["gg40br", "gg40news", "aag", "cat561", "cat567"]),

 dict(slug="gas-released-at-disconnect-push-on-vs-acme-vs-bayonet", date="2027-01-07", topic="Emissions",
  title="Push-on, screw-on or bayonet: how much propane escapes each time the nozzle comes off",
  nav="Gas released at disconnect",
  question="How much propane does an autogas nozzle release when you disconnect it?",
  desc="ELAFLEX's own catalogue figures for gas released at disconnect, by connector type: under 1 cm³ for push-on K15 nozzles, 1.7 to 1.9 cm³ for ACME, 2.2 cm³ for bayonet.",
  summary="By ELAFLEX's published figures, its push-on nozzles (GasGuard GG40 and ZVG 2 EURO UL) release less than 1 cm³ of gas per disconnect, its screw-on ACME nozzles 1.7 to 1.9 cm³, and its bayonet GG30 2.2 cm³. All sit under the 4 cm³ ceiling in South Coast AQMD Rule 1177. The connector type, more than the nozzle body, sets the number.",
  body="""<p>Every LPG nozzle traps a little liquid between its seal and the vehicle's fill valve. When the nozzle comes off, that liquid flashes to gas. Makers publish the trapped volume in cubic centimetres, and it is one of the few nozzle figures that can be compared line for line.</p>
[[chart:release]]
<h2>The connector sets the number</h2>
<p>ELAFLEX builds nozzles for three connector families, and its catalogue shows the release volume moving with the connector. The screw-on ACME nozzles, GasGuard and ZVG 2 alike, sit at 1.7 to 1.9 cm³. The bayonet GG30 is higher at 2.2 cm³. The two push-on nozzles for K15 and EURO valves are both stated as less than 1 cm³.</p>
<p>Read the top two bars with care. "Less than 1 cm³" is an upper bound. ELAFLEX does not say whether the GG40 releases 0.9 or 0.3, so the chart cannot rank the GG40 against the ZVG 2 EURO UL.</p>
<h2>Against the one published limit</h2>
<p>South Coast AQMD Rule 1177, which covers LPG transfer in the Los Angeles basin, defines a low emission connector as one designed to release at most 4 cubic centimetres of LPG when disconnected. Every ELAFLEX figure on the chart is under that line: the bayonet GG30 at a little over half of it, the push-on nozzles at under a quarter. The rule sets a ceiling for one air district. It is not a national requirement.</p>
<h2>What it adds up to</h2>
<p>A school bus depot that makes 60 fills a day disconnects about 15,000 times in a 250-day year. At 1.7 cm³ that is roughly 25 litres of liquid propane released at the nozzle; at a bound of 1 cm³ it is under 15. Neither is a large volume. The operator's interest is as much the hand next to the fill valve as the air permit.</p>""",
  faqs=[("How much gas does a K15 push-on nozzle release at disconnect?", "ELAFLEX publishes less than 1 cm³ for both the GasGuard GG40 and the ZVG 2 EURO UL."),
        ("How much does an ACME propane nozzle release at disconnect?", "ELAFLEX's catalogue gives about 1.7 cm³ for the GasGuard GG20H and GG20DN and for the ZVG 2 ACME."),
        ("Is less than 1 cm³ a measured figure?", "No. It is an upper bound published by the maker, so it cannot be ranked against an exact figure below 1 cm³.")],
  sources=["gg40br", "cat567", "cat561", "info215", "r1177"]),

 dict(slug="zvg-2-euro-ul-vs-gasguard-gg40", date="2027-01-14", topic="ZVG 2",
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
<p>The GG40 hangs in the NB-GG boot used by GasGuard ACME nozzles, so a site converting a GG20 hose to K15 keeps its boot. The ZVG 2 uses the NB-ZVG boot. Both take ELAFLEX's LPG 16 hose and an ARK 19 safety break.</p>""",
  faqs=[("Do the ZVG 2 EURO UL and the GG40 fit the same vehicle valve?", "ELAFLEX describes both as push-on nozzles to ISO 19825. Confirm the fit for your vehicles with the current ELAFLEX data sheet."),
        ("Which flows faster, the GG40 or the ZVG 2?", "On published figures the GG40: up to 17 GPM, against up to 50 L/min (about 13.2 GPM) for the ZVG 2."),
        ("How much does the ZVG 2 EURO UL weigh?", "About 1.41 kg according to ELAFLEX's catalogue. ELAFLEX has not published a weight for the GG40.")],
  sources=["gg40br", "cat567", "cat561"]),

 dict(slug="gg40-warranty-and-maintenance-what-elaflex-says", date="2027-01-21", topic="GG40",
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
<p>Ask the supplier for the GG40 service manual and seal-kit number, the warranty terms in full (what starts the 18 months, and what voids it), and whether repairs may be done in-house or only by a service centre.</p>""",
  faqs=[("How long is the GasGuard GG40 warranty?", "18 months, manufacturer's, according to ELAFLEX's 2025 GG40 brochure."),
        ("Is there a GG40 service manual?", "ELAFLEX had not published one in the documents this site holds as of December 2026. Ask your supplier for the current manual."),
        ("How often are GasGuard ACME nozzles serviced?", "ELAFLEX's GG1 and GG20 manual sets a daily visual check, a full inspection every 6 to 12 months, and a seal kit every 24 months.")],
  sources=["gg40br", "manual", "rm"]),

 dict(slug="the-hose-kit-behind-the-nozzle-ark-19-lpg-16", date="2027-01-28", topic="Hose kits",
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
<p>The GG40 is published at up to 17 GPM, about 64 L/min. The ARK 19 is rated for flows up to 50 L/min. ELAFLEX sells the two together, so it evidently accepts the pairing, but the catalogue figure for the pull-away is the lower of the two. A specifier designing for the GG40's full flow should ask ELAFLEX which figure governs the set.</p>""",
  faqs=[("What pull-away does ELAFLEX pair with the GG40?", "The ARK 19.3, the ¾\" NPT version of its ARK 19 safety break."),
        ("At what force does the ARK 19 separate?", "At an axial pull of 200 to 500 N, in line with EN 14678-1, according to ELAFLEX's catalogue."),
        ("What pressure is LPG 16 S hose rated for?", "25 bar working pressure, 40 bar test pressure, burst above 100 bar.")],
  sources=["gg40br", "cat563", "cat116", "lpgul", "ark19"]),

 dict(slug="which-elaflex-nozzle-fits-which-fill-valve", date="2027-02-04", topic="Choosing",
  title="""Which ELAFLEX nozzle fits which fill valve: K15, EURO, ACME, DISH and bayonet""",
  nav="""Nozzle by fill valve""",
  question="""Which ELAFLEX LPG nozzle fits my vehicle's fill valve?""",
  desc="""ELAFLEX makes LPG nozzles for five fill-valve types. A table of which nozzle fits which valve, with the standard and published release figure for each.""",
  summary="""The fill valve on the vehicle decides the nozzle. For push-on K15 and EURO valves ELAFLEX makes the GasGuard GG40 and the ZVG 2 EURO, EURO UL and K. For 1¾ inch ACME threaded valves it makes the GasGuard GG1 and GG20 ranges and the ZVG 2 ACME. For DISH claw valves it makes the ZVG 2 DISH, and for bayonet valves the GasGuard GG30.""",
  body="""<p>An LPG nozzle is built around its coupling, the front end that locks to the vehicle. ELAFLEX's catalogue lists nozzles for five coupling types. The first thing to settle is which one is on the vehicle; the rest of the choice follows from it.</p>
<table><thead><tr><th>Fill valve</th><th>How it connects</th><th>ELAFLEX nozzle</th><th>Standard ELAFLEX cites</th><th>Published release at disconnect</th></tr></thead><tbody>
<tr><th>K15 quick connect</th><td>Push on</td><td>GasGuard GG40</td><td>EN 13760, UN R 67, ISO 19825</td><td>less than 1 cm³</td></tr>
<tr><th>EURO and K</th><td>Push in</td><td>ZVG 2 EURO, ZVG 2 EURO UL, ZVG 2 K</td><td>EN 13760, ISO 19825</td><td>less than 1 cm³</td></tr>
<tr><th>1¾" ACME</th><td>Screw on</td><td>GasGuard GG1 and GG20 ranges, ZVG 2 ACME</td><td>EN 12806 (GasGuard also AS/NZS 1596 and 1425)</td><td>1.7 to 1.9 cm³</td></tr>
<tr><th>DISH</th><td>Claw</td><td>ZVG 2 DISH</td><td>EN 12806</td><td>less than 1 cm³</td></tr>
<tr><th>Bayonet</th><td>Twist lock</td><td>GasGuard GG30</td><td>EN 12806</td><td>2.2 cm³</td></tr>
</tbody></table>
<p class="meta">From ELAFLEX catalogue pages 561 to 562 and 567 to 574, the GG40 brochure and GasGuard Information 2.15.</p>
<h2>In the United States</h2>
<p>Two of the five matter for US autogas. New vehicles since 1 January 2020 carry the K15 quick-connect valve, which takes a push-on nozzle. ELAFLEX says it designed the GasGuard GG40 for that valve in the US and Canadian markets. Its ZVG 2 EURO UL is a second push-on nozzle built to the same ISO 19825; confirm its fit for a given vehicle with ELAFLEX. Older vehicles carry the 1¾" ACME thread and take a GasGuard GG1 or GG20, which ELAFLEX's catalogue also lists for mobile and small stationary tanks.</p>
<p>The Department of Energy's page on US propane fueling names only those two. Of the others, the catalogue calls DISH the Italian claw coupling, and for bayonet valves its ZVG 2 page points to the GG30 in a note.</p>
<h2>One body, several couplings</h2>
<p>The ZVG 2 is modular. ELAFLEX states that the nozzle body, meaning the valve body and operating mechanism, is identical for all coupling types, and the ACME, DISH and EURO couplings are separate front ends. The published weights differ with the coupling: about 1.5 kg for ACME, 1.2 kg for DISH and 1.4 kg for EURO.</p>
<p>ELAFLEX's documents describe no such swap for the GasGuard nozzles. A GG20 is sold as an ACME nozzle and a GG40 as a push-on nozzle.</p>
<h2>What the table does not settle</h2>
<p>The coupling is the first match, not the only one. The nozzle inlet has to match the hose thread, the boot on the dispenser has to hold the nozzle, and the local code decides whether a hold-open latch is allowed. The guides on <a href="/guides/gg40-dispenser-compatibility.html">dispenser compatibility</a> and <a href="/guides/autogas-hose-kits.html">hose kits</a> cover those.</p>""",
  faqs=[("""Which ELAFLEX nozzle fits a K15 fill valve?""", """The GasGuard GG40, which ELAFLEX designed for the US and Canadian K15 market. The ZVG 2 EURO UL is ELAFLEX's other push-on nozzle built to ISO 19825."""),
        ("""Which ELAFLEX nozzle fits an ACME fill valve?""", """The GasGuard GG1 and GG20 ranges and the ZVG 2 ACME all have the 1¾ inch ACME threaded coupling."""),
        ("""Can a ZVG 2 be changed from ACME to EURO?""", """ELAFLEX describes the ZVG 2 body as identical for all coupling types, with ACME, DISH and EURO as separate couplings. Ask ELAFLEX or a distributor before converting a nozzle in service.""")],
  sources=["cat561", "cat567", "gg40br", "info215", "afdc"]),

 dict(slug="latched-or-unlatched-elaflex-nozzles-and-ul", date="2027-02-11", topic="Choosing",
  title="""Latched or unlatched: what the hold-open latch changes on an ELAFLEX nozzle""",
  nav="""Latched or unlatched""",
  question="""Should I order an ELAFLEX LPG nozzle with or without a hold-open latch?""",
  desc="""What the hold-open latch does on ELAFLEX LPG nozzles, and what ELAFLEX publishes about UL coverage for the latched GG40, ZVG 2 EURO UL and GG20.""",
  summary="""The hold-open latch keeps the lever pulled so the operator does not have to squeeze it for the whole fill. ELAFLEX states that both latched and unlatched GG40 nozzles are UL approved, and that latched ZVG 2 EURO UL nozzles are covered by UL 125 and UL 567. On the GG20 range it states the latch option is not UL listed. Whether a latch is allowed at a given site is a question for the local code authority.""",
  body="""<p>A hold-open latch is a catch on the lever. ELAFLEX's catalogue gives its purpose in one line: to assist the customer in holding the lever during the refuelling process. A nozzle without one is sometimes called a deadman type, because flow stops when the hand lets go.</p>
<h2>What ELAFLEX publishes, nozzle by nozzle</h2>
<table><thead><tr><th>Nozzle</th><th>Latch</th><th>What ELAFLEX states about UL</th><th>Source</th></tr></thead><tbody>
<tr><th>GasGuard GG40</th><td>Latched and unlatched versions</td><td>Both versions are UL approved</td><td>GG40 brochure, 2025</td></tr>
<tr><th>ZVG 2 EURO UL, ZVG 2 K</th><td>Latch as standard</td><td>Latched ZVG 2 EURO UL nozzles are covered by UL 125 and UL 567</td><td>Catalogue pages 573 to 574</td></tr>
<tr><th>GasGuard GG20 range</th><td>Option, part number suffix L</td><td>The nozzle is UL listed to UL 125; the latch option is not UL listed</td><td>GasGuard Information 2.15</td></tr>
<tr><th>ZVG 2 ACME, DISH, EURO</th><td>Latch fitted; suffix D orders it without</td><td>No UL statement on these pages; the EURO type is TÜV-approved to EN 13760 and ISO 19825</td><td>Catalogue pages 561 to 562</td></tr>
</tbody></table>
<p>The GG20 line is the one to read twice. A GG20 ordered with the L suffix is a UL-listed nozzle carrying an option the listing does not cover. A site that needs every part of the nozzle inside a UL listing should raise that with its supplier before ordering.</p>
<h2>The deadman version</h2>
<p>ELAFLEX's ZVG 2 catalogue page lists a version without hold-open latch, suffix D, and describes it as required at some dispensers. That is the catalogue acknowledging what installers already know: some sites and some jurisdictions want the operator's hand on the lever for the whole fill.</p>
<h2>Who decides</h2>
<p>ELAFLEX publishes what its nozzles are approved to. It does not decide what a site may install. In the US that falls to NFPA 58 as adopted by the state and to the authority having jurisdiction, usually the fire marshal or the state LP-gas regulator. The GG40 brochure makes the same kind of deferral on protective equipment: not necessary, unless required by local codes or regulations.</p>
<p>The practical order is to ask the authority first and order the nozzle second.</p>""",
  faqs=[("""Is the latched GG40 UL approved?""", """ELAFLEX's 2025 brochure states that both latched and unlatched versions of the GG40 are UL approved."""),
        ("""Is the hold-open latch on a GG20 covered by its UL listing?""", """No. ELAFLEX's GasGuard Information 2.15 describes the latch option for the GG20 range as not UL listed."""),
        ("""Who decides whether I can use a latched nozzle?""", """The authority having jurisdiction, under NFPA 58 as adopted in your state. ELAFLEX publishes what its nozzles are approved to, not what a site may install.""")],
  sources=["gg40br", "cat567", "cat561", "info215"]),

 dict(slug="k15-or-acme-which-fill-valve-is-on-my-vehicle", date="2027-02-18", topic="K15",
  title="""K15 or ACME: working out which fill valve a propane vehicle has""",
  nav="""K15 or ACME""",
  question="""How do I know if my propane vehicle has a K15 or an ACME fill valve?""",
  desc="""New propane vehicles since 1 January 2020 carry a K15 quick-connect fill valve; older ones carry a 1¾ inch ACME thread. How to tell them apart.""",
  summary="""The vehicle's age is the first clue. The US Department of Energy states that NFPA 58, from its 2017 edition, requires the K15 connector on all new vehicles as of 1 January 2020. Earlier vehicles carry the 1¾ inch ACME threaded valve. A K15 valve takes a nozzle that pushes on; an ACME valve has a thread the nozzle screws onto.""",
  body="""<p>A fleet that has bought propane vehicles on both sides of 2020 has two kinds of fill valve in the yard, and a nozzle made for one does not connect to the other. There are two ways to tell which a vehicle has.</p>
<h2>By date</h2>
<p>The US Department of Energy's Alternative Fuels Data Center states that NFPA 58, beginning with the 2017 edition, requires all new vehicles to be equipped with the quick-release Type K15 connector as of 1 January 2020. A vehicle that was new after that date should have K15. The same page says the ACME screw-on connector has been in use since 1994 for vehicles and bottle filling, so an older vehicle will have ACME unless someone has changed the valve since.</p>
<p>The requirement as the Department of Energy states it is for new vehicles. It says nothing about converting older ones, so ACME vehicles will be at dispensers for as long as those vehicles stay in service.</p>
<h2>By looking at the valve</h2>
<p>The two connect differently, and that shows. ELAFLEX's catalogue calls the 1¾" ACME a threaded coupling: the fill valve carries an external thread and the nozzle's connector nut screws onto it. K15 is a quick-connect: ELAFLEX describes the GG40 as a push-on nozzle whose locking segments grip the valve, with no thread to turn.</p>
<p>If the fill valve has a coarse thread around its outside, it is ACME. If it is a smooth profile with no thread, it is a quick-connect type. When in doubt, ask the dealer or the company that fitted the propane system.</p>
<h2>What changes at the dispenser</h2>
<table><thead><tr><th></th><th>ACME vehicle</th><th>K15 vehicle</th></tr></thead><tbody>
<tr><th>Connection</th><td>Screw the nozzle on</td><td>Push the nozzle on</td></tr>
<tr><th>ELAFLEX nozzle</th><td>GasGuard GG1 or GG20 range</td><td>GasGuard GG40</td></tr>
<tr><th>Published release at disconnect</th><td>1.7 to 1.9 cm³</td><td>less than 1 cm³</td></tr>
<tr><th>Protective equipment</th><td>Gloves and face shield, per the Department of Energy</td><td>Not required, per the Department of Energy; ELAFLEX adds unless local codes require it</td></tr>
</tbody></table>
<p>The Department of Energy page also notes that the K15 nozzle allows one-handed fueling and limits emissions at disconnection.</p>
<h2>A fleet with both</h2>
<p>The Department of Energy states that for vehicles with the ACME connector there is an adapter for the Type K15 nozzle, and adds that anyone buying a vehicle should order the connector that matches their planned dispenser. ELAFLEX's documents that this site holds do not mention such an adapter; its catalogue offers a separate nozzle for each valve. A site serving both kinds of vehicle should settle the question with its dispenser supplier and its code authority before relying on one. The guide on <a href="/guides/gg40-vs-gg20-acme-vs-k15.html">GG40 and GG20</a> sets the two nozzles side by side.</p>""",
  faqs=[("""Which propane vehicles have a K15 fill valve?""", """New vehicles since 1 January 2020. The US Department of Energy states that NFPA 58, from its 2017 edition, requires the K15 connector on all new vehicles from that date."""),
        ("""Do I have to convert an older vehicle from ACME to K15?""", """The requirement, as the US Department of Energy states it, applies to new vehicles. It does not mention converting older ones."""),
        ("""How can I tell K15 from ACME by looking?""", """An ACME fill valve has an external thread that the nozzle screws onto. A K15 valve has no thread; the nozzle pushes on and locks.""")],
  sources=["afdc", "gg40br", "cat567", "info215", "aag"]),

 dict(slug="south-coast-aqmd-rule-1177-lpg-low-emission-connectors", date="2027-02-25", topic="Codes",
  title="""South Coast AQMD Rule 1177: what the 4 cm³ connector limit covers""",
  nav="""AQMD Rule 1177""",
  question="""What does South Coast AQMD Rule 1177 require of LPG nozzles and connectors?""",
  desc="""Rule 1177 limits LPG released at disconnect to 4 cm³ in the South Coast air district and sets daily leak checks. What the rule says and who it applies to.""",
  summary="""South Coast AQMD Rule 1177, adopted on 1 June 2012, covers LPG transfer and dispensing in the Los Angeles basin. It defines a low emission connector as one designed to release at most 4 cubic centimetres of LPG when disconnected, and requires such connectors after 31 December 2013. Facilities that sell LPG to end users must also check connectors for leaks every day. ELAFLEX's published release figures, from under 1 to 2.2 cm³, are all below the limit.""",
  body="""<p>Rule 1177 is an air-quality rule, not a fire code. Its stated purpose is to reduce emissions of volatile organic compounds from the transfer and dispensing of LPG. It applies inside the South Coast Air Quality Management District, which covers the Los Angeles basin, and nowhere else.</p>
<h2>What it applies to</h2>
<p>The rule covers the transfer of LPG from any cargo tank, stationary storage tank or cylinder into any other cargo tank, stationary storage tank, cylinder or portable storage tank. That takes in bulk plants, delivery trucks and dispensing sites.</p>
<p>Three exemptions are written into it. The rule does not apply to filling a container with a water capacity under four gallons, or to facilities already regulated under Rule 1173 for petroleum facilities and chemical plants. One of its provisions also does not apply to cylinders dedicated to and installed on recreational vehicles.</p>
<h2>The connector limit</h2>
<p>The rule defines an LPG low emission connector as any component, including an adapter, hose, fitting, valve or coupling, used to transfer LPG from one container to another and designed to result in a maximum emission release of four cubic centimetres of LPG when disconnected. After 31 December 2013, the tank or cylinder used to transfer or dispense LPG must be fitted exclusively with such connectors, kept vapor tight and liquid tight except while connecting or disconnecting.</p>
[[chart:release]]
<h2>The daily check</h2>
<p>From 1 January 2013, a facility that offers LPG for sale to an end user must:</p>
<ul>
<li>physically check all connectors involved in LPG transfer every day for evidence of leakage, such as odorant, hissing or staining;</li>
<li>run a periodic training program for the employees who do the checks, with written procedures and dated records;</li>
<li>take any leaking connector out of service until it is repaired or replaced and inspected, and record the leak and the repair;</li>
<li>keep the records for at least two years.</li>
</ul>
<p>Storage and cargo tanks that supply other tanks carry a further inspection every 90 days.</p>
<h2>Outside the district</h2>
<p>No other US air district is cited in the ELAFLEX documents this site holds, and the rule has no force outside South Coast. It is still the only published numeric ceiling for release at disconnect that we have found, which makes it a useful yardstick for reading a maker's figure anywhere.</p>""",
  faqs=[("""What is the release limit in AQMD Rule 1177?""", """A low emission connector is one designed to release at most 4 cubic centimetres of LPG when disconnected."""),
        ("""Where does Rule 1177 apply?""", """Only within the South Coast Air Quality Management District, which covers the Los Angeles basin."""),
        ("""Do ELAFLEX nozzles meet the 4 cm³ limit?""", """ELAFLEX's published release figures run from less than 1 cm³ for its push-on nozzles to 2.2 cm³ for the bayonet GG30, all below 4 cm³. Confirm compliance for a specific site with the air district.""")],
  sources=["r1177", "gg40br", "cat567", "cat561", "info215"]),

 dict(slug="gasguard-family-gg1-gg20-gg30-gg40", date="2027-03-04", topic="GasGuard",
  title="""The GasGuard family: what the GG1, GG20, GG30 and GG40 are each for""",
  nav="""The GasGuard family""",
  question="""What is the difference between the ELAFLEX GasGuard GG1, GG20, GG30 and GG40?""",
  desc="""ELAFLEX's four GasGuard LPG nozzles differ mainly by coupling: GG1 and GG20 are ACME, GG30 is bayonet, GG40 is K15. Published figures for each in one table.""",
  summary="""The four GasGuard nozzles differ first by the fill valve they connect to. The GG1 and GG20 screw onto 1¾ inch ACME valves, and the GG20 has a longer connector nut for fill points that are hard to reach. The GG30 fits bayonet valves. The GG40 is the push-on nozzle for K15 quick-connect valves. Within the GG1 and GG20 ranges, the letters after the number name the nose piece.""",
  body="""<p>GasGuard is the nozzle line of ELAFLEX PACIFIC. Three of its four members share a catalogue layout and most of their construction. The fourth, the GG40, arrived in 2025 with a brochure and fewer published figures.</p>
<table><thead><tr><th>Nozzle</th><th>Coupling</th><th>Flow</th><th>Release at disconnect</th><th>Weight</th></tr></thead><tbody>
<tr><th>GG1</th><td>1¾" ACME</td><td>up to 63 L/min</td><td>1.7 to 1.9 cm³</td><td>about 1.8 kg</td></tr>
<tr><th>GG20</th><td>1¾" ACME, long connector nut</td><td>up to 63 L/min</td><td>1.7 to 1.9 cm³</td><td>about 2.0 kg</td></tr>
<tr><th>GG30</th><td>Bayonet</td><td>60 L/min</td><td>2.2 cm³</td><td>about 1.9 kg</td></tr>
<tr><th>GG40</th><td>K15 quick connect</td><td>up to 17 GPM (about 64 L/min)</td><td>less than 1 cm³</td><td>not published</td></tr>
</tbody></table>
<p class="meta">From ELAFLEX catalogue pages 567 to 572, rev. 11.2022, and the GG40 brochure, 2025.</p>
<h2>What the three older nozzles share</h2>
<p>The catalogue gives the GG1, GG20 and GG30 the same ratings: 25 bar (362 psi) maximum working pressure, burst pressure above 100 bar, and a temperature range of -40 °C to +110 °C. Each has an aluminium body, a stainless steel swivel and a 300 micron strainer fitted as standard. Each is described as unable to discharge LPG to the atmosphere when the lever is pulled while the nozzle is not coupled.</p>
<p>For the GG40, ELAFLEX has published none of those three ratings in the brochure this site holds.</p>
<h2>GG1 and GG20: the letters name the nose piece</h2>
<p>Both ACME ranges come in three versions, and the catalogue ties each to a kind of site:</p>
<ul>
<li><strong>GG1E and GG20:</strong> the base type, for industrial and attended refuelling. Release on valve closure 1.9 cm³.</li>
<li><strong>GG1EH and GG20H:</strong> a hybrid nose piece with low lever force, also for industrial and attended refuelling. Release 1.7 cm³.</li>
<li><strong>GG1DN and GG20DN:</strong> a patented dual nose piece, described as suited for use by the general public and untrained personnel, meaning self-service. Release 1.7 cm³.</li>
</ul>
<p>The difference between the two ranges is reach. The GG20 has a long connector nut for what the catalogue calls hard to reach fill points, and it weighs about 0.2 kg more for it.</p>
<h2>GG30: the bayonet nozzle</h2>
<p>The GG30 connects to bayonet fill valves to EN 12806. The catalogue describes a four-slot design that makes connecting easier, a nose piece redesigned to reduce the gas released on valve closure, and a dual sealing system meant to reduce leakage at a badly worn fill point.</p>
<h2>GG40: the K15 nozzle</h2>
<p>ELAFLEX states that it designed the GG40 for the US and Canadian markets and the K15 quick-connect system, to EN 13760, UN R 67 and ISO 19825. It pushes on where the others screw or twist, and its published release figure is the lowest of the four. The page on the <a href="/gg40/">GG40</a> lists what is and is not published about it.</p>
<h2>Options across the range</h2>
<p>The catalogue lists the same suffix letters for the GG1 and GG20: J for a magnet in the guard, used with dispensers that switch by reed contact; L for a hold-open latch; G for an orange splashguard; B for a hard anodised connector with a brass ACME insert. The GG30 lists J, L and the splashguard.</p>""",
  faqs=[("""What is the difference between a GG1 and a GG20?""", """Both are 1¾ inch ACME nozzles with the same published flow and pressure ratings. The GG20 has a long connector nut for fill points that are hard to reach and weighs about 2.0 kg against about 1.8 kg."""),
        ("""Which GasGuard nozzle is for self-service?""", """ELAFLEX's catalogue describes the dual nose piece versions, GG1DN and GG20DN, as suited for use by the general public and untrained personnel."""),
        ("""Which GasGuard nozzle fits a K15 valve?""", """The GG40. The GG1 and GG20 are ACME nozzles and the GG30 is a bayonet nozzle.""")],
  sources=["cat567", "gg40br"]),

 dict(slug="zvg-2-versions-acme-dish-euro-euro-ul-k", date="2027-03-11", topic="ZVG 2",
  title="""The ZVG 2 versions: ACME, DISH, EURO, EURO UL and K""",
  nav="""ZVG 2 versions""",
  question="""What versions of the ELAFLEX ZVG 2 LPG nozzle are there?""",
  desc="""The ELAFLEX ZVG 2 comes with ACME, DISH or EURO couplings, plus the EURO UL and K types. Published release, weight, temperature range and inlet threads.""",
  summary="""ELAFLEX's catalogue lists five ZVG 2 types. The ZVG 2 ACME, DISH and EURO share one nozzle body and differ by coupling. The ZVG 2 EURO UL and ZVG 2 K are push-in types rated to -40 °C with a hold-open latch as standard, and the EURO UL carries a UL listing. All five are rated for up to 50 L/min at 25 bar working pressure.""",
  body="""<p>The ZVG 2 is ELAFLEX's modular LPG nozzle. The catalogue states that the nozzle body, meaning the valve body and operating mechanism, is identical for all coupling types. What changes is the front end and, on two types, the cold rating and the listing.</p>
<table><thead><tr><th>Type</th><th>Coupling</th><th>Release at disconnect</th><th>Weight</th><th>Temperature range</th></tr></thead><tbody>
<tr><th>ZVG 2 ACME</th><td>1¾" threaded, for vehicle connections to EN 12806</td><td>about 1.7 cm³</td><td>about 1.5 kg</td><td>-25 to +70 °C</td></tr>
<tr><th>ZVG 2 DISH</th><td>Claw, for vehicle connections to EN 12806</td><td>less than 1 cm³</td><td>about 1.2 kg</td><td>-25 to +70 °C</td></tr>
<tr><th>ZVG 2 EURO</th><td>Push-in, to EN 13760</td><td>less than 1 cm³</td><td>about 1.4 kg</td><td>-25 to +70 °C</td></tr>
<tr><th>ZVG 2 EURO UL</th><td>Push-in, nozzle to ISO 19825</td><td>less than 1 cm³</td><td>about 1.41 kg</td><td>-40 to +70 °C</td></tr>
<tr><th>ZVG 2 K</th><td>Push-in, with a brass and PA coupling slider</td><td>less than 1 cm³</td><td>about 1.55 kg</td><td>-40 to +70 °C</td></tr>
</tbody></table>
<p class="meta">From ELAFLEX catalogue pages 561 to 562, rev. 7.2025, and pages 573 to 574, rev. 11.2022.</p>
<p>Every type is rated for propane, butane and their mixtures at up to 50 L/min, with 25 bar working pressure, 40 bar test pressure and burst above 100 bar.</p>
<h2>The cold rating</h2>
<p>The standard ACME, DISH and EURO types go down to -25 °C. For colder sites the catalogue lists a low temperature type, suffix LT, rated to -40 °C and built with low temperature versions of four parts. The EURO UL and K types are rated to -40 °C as listed, with low temperature seals as standard.</p>
<h2>Approvals</h2>
<p>For the EURO type the catalogue cites a TÜV certificate, number 1321 Z 0040/8/01, to EN 13760 and ISO 19825, and an ATEX certificate. For the EURO UL it states that the nozzle is Underwriters Laboratory listed under file reference MH17142, that it meets EN 13760, UN R 67 and ISO 19825, and that latched EURO UL nozzles are covered by UL 125 and UL 567.</p>
<p>The catalogue does not say which fill valve the K type is for beyond calling it a push-in coupling. Anyone considering it should ask ELAFLEX.</p>
<h2>Inlet threads</h2>
<p>The last part of the type number names the hose inlet. The ACME, DISH and EURO types are listed with three: M 30 x 1.5 left-hand male (.M30), 1 inch BSP female (.1) and ¾ inch NPT female (.3). The EURO UL and K are listed with ¾ inch NPT female only.</p>
<h2>Options</h2>
<ul>
<li><strong>M:</strong> a magnet in the guard, for dispensers that switch by reed contact.</li>
<li><strong>D:</strong> no hold-open latch, the deadman type, which the catalogue says is required at some dispensers.</li>
<li><strong>LT:</strong> the low temperature type to -40 °C.</li>
<li><strong>EA 866:</strong> a scuffguard in black or orange carrying the LPG fuel identification to EN 16942.</li>
</ul>
<h2>One limit on repair</h2>
<p>The spare parts page lists seals, the swivel, couplings and small parts by number. It also carries a note: the nozzle body is not available as a spare part. A ZVG 2 with a damaged body is replaced, not rebuilt. ELAFLEX points to its Information 3.09 and an online configurator for the full order number breakdown.</p>""",
  faqs=[("""How many versions of the ZVG 2 are there?""", """ELAFLEX's catalogue lists five types: ZVG 2 ACME, DISH and EURO, which share one body, and the ZVG 2 EURO UL and ZVG 2 K."""),
        ("""Which ZVG 2 is UL listed?""", """The ZVG 2 EURO UL. The catalogue gives UL file reference MH17142 and states that latched EURO UL nozzles are covered by UL 125 and UL 567."""),
        ("""How cold can a ZVG 2 work?""", """The standard ACME, DISH and EURO types are rated to -25 °C and the LT version to -40 °C. The EURO UL and K types are rated to -40 °C.""")],
  sources=["cat561", "cat567"]),

 dict(slug="lpg-16-or-lpg-16-s-elaflex-autogas-hoses", date="2027-03-18", topic="Hoses",
  title="""LPG 16 or LPG 16 S: ELAFLEX's two autogas hoses, and the marking on them""",
  nav="""LPG 16 or LPG 16 S""",
  question="""What is the difference between ELAFLEX LPG 16 and LPG 16 S hose?""",
  desc="""ELAFLEX LPG 16 S is the standard autogas hose, rated to -30 °C. LPG 16 is the cold-region type, rated to -40 °C. Shared ratings, construction and hose marking.""",
  summary="""The two hoses share a 16 mm bore, a 25 bar working pressure and a burst pressure above 100 bar. They differ in cold rating and cover. LPG 16 S is rated from -30 °C to +70 °C and ELAFLEX calls it the new standard dispensing hose for autogas. LPG 16 is rated to -40 °C, has a pricked cover, and is described as suitable for cold regions.""",
  body="""<p>ELAFLEX's catalogue page 116 lists two dispensing hoses for LPG. On most figures they are the same hose.</p>
<table><thead><tr><th></th><th>LPG 16 S</th><th>LPG 16</th></tr></thead><tbody>
<tr><th>Bore</th><td>16 mm (⅝ inch)</td><td>16 mm (⅝ inch)</td></tr>
<tr><th>Outside diameter</th><td>26 mm</td><td>26 mm</td></tr>
<tr><th>Working pressure</th><td>25 bar</td><td>25 bar</td></tr>
<tr><th>Test pressure</th><td>40 bar</td><td>40 bar</td></tr>
<tr><th>Burst pressure</th><td>above 100 bar</td><td>above 100 bar</td></tr>
<tr><th>Bend radius</th><td>80 mm</td><td>80 mm</td></tr>
<tr><th>Weight</th><td>about 0.5 kg per metre</td><td>about 0.5 kg per metre</td></tr>
<tr><th>Temperature range</th><td>-30 to +70 °C</td><td>-40 to +70 °C</td></tr>
<tr><th>Cover</th><td>smooth, black or orange</td><td>pricked, black or orange</td></tr>
</tbody></table>
<p class="meta">From ELAFLEX catalogue page 116.</p>
<h2>Which one ELAFLEX points to</h2>
<p>The catalogue calls LPG 16 S the new standard dispensing hose for autogas, suitable for most applications, with very low permeation. It describes LPG 16, especially in black, as highly cold flexible and therefore also suitable for use in cold regions. The choice it sets out is by climate: a site that sees temperatures below -30 °C is outside the LPG 16 S rating.</p>
<p>The GG40 brochure names LPG 16 S as the hose in its hanging hardware set and describes it as UL listed.</p>
<h2>How the hose is built</h2>
<p>Both types have three layers. The lining is black NBR, seamlessly extruded, plasticiser-free and described as low permeation and electrically dissipative. The reinforcement is textile braid with crossed tinned copper strands that can be connected electrically at the couplings. The cover is CR, abrasion resistant and ageing resistant.</p>
<h2>Reading the marking</h2>
<p>The hoses carry a continuous embossed marking. The catalogue's example for LPG 16 S reads, leaving out two symbols that do not reproduce in text:</p>
<p><code>ELAFLEX · LPG 16 S · EN 1762 D · AS 1869 · Ω · PN 25 · M · MADE IN GERMANY · 4Q-21</code></p>
<p>Some of that can be matched to the page. LPG 16 S is the type. EN 1762 is the hose standard the catalogue says both types meet, and AS 1869 is the Australian standard it says they are approved to. PN 25 matches the 25 bar working pressure. The LPG 16 marking adds -40 °C. The catalogue does not explain the Ω and M symbols or the closing code on this page; the closing code has the form of a quarter and a year.</p>
<h2>What the page does not give</h2>
<p>The page carries a pressure drop chart for 5 metre hose assemblies, measured with a test fluid, not with LPG. This site has not transcribed it, because the values cannot be read reliably from the printed curve. ELAFLEX publishes no service life for either hose on this page.</p>""",
  faqs=[("""Which ELAFLEX LPG hose is for cold climates?""", """LPG 16, rated from -40 °C to +70 °C. LPG 16 S is rated from -30 °C."""),
        ("""What pressure are LPG 16 and LPG 16 S rated for?""", """Both are rated 25 bar working pressure and 40 bar test pressure, with burst pressure above 100 bar."""),
        ("""What does PN 25 on an ELAFLEX LPG hose mean?""", """It matches the 25 bar working pressure the catalogue lists for both hose types.""")],
  sources=["cat116", "gg40br"]),

 dict(slug="ark-19-pull-away-where-it-goes-and-which-version", date="2027-03-25", topic="Hose kits",
  title="""The ARK 19 pull-away: where it sits in the hose, and which version is which""",
  nav="""ARK 19 position and versions""",
  question="""Where is the ELAFLEX ARK 19 pull-away installed, and what versions are there?""",
  desc="""ELAFLEX fits the ARK 19 pull-away between a short connection hose and the long LPG hose. Its versions by thread and body material, and its -25 °C limit.""",
  summary="""ELAFLEX's catalogue shows the ARK 19 fitted between a short connection hose of 0.3 to 1.0 m and the long LPG hose of 3 to 5 m, with a stainless steel lanyard fixing it to the stanchion or pump. It comes with ¾ inch NPT, ¾ inch BSP or M 30 threads, in bronze or stainless steel. Its published temperature range starts at -25 °C, which is warmer than the cold limit of the hose it joins.""",
  body="""<p>A pull-away, which ELAFLEX calls a safety break, is the part that lets go when a vehicle drives off with the nozzle still connected. The ARK 19 is ELAFLEX's DN 19 version for LPG hoses. An earlier article covered <a href="/news/the-hose-kit-behind-the-nozzle-ark-19-lpg-16.html">its ratings alongside the hose</a>. This one covers where it goes and how to tell the versions apart.</p>
<h2>Where it sits</h2>
<p>The catalogue states that the ARK is generally assembled between a short connection hose and the long LPG hose, and its drawing gives the lengths: 0.3 to 1.0 m for the short hose and 3 to 5 m for the long one. A polyurethane break sleeve, the BS 19, covers the joint.</p>
<p>A stainless steel lanyard, about 300 mm long as standard, fastens the ARK to the stanchion or the pump. The lanyard is what the pull works against. Other lengths are available on request.</p>
<h2>What happens at separation</h2>
<p>The ARK separates at an axial pull of 200 to 500 N, in line with EN 14678-1. It has a self-closing check valve at each end, so both halves close, and the catalogue describes the escape of gas as minimal. It can be reassembled under pressure without tools.</p>
<p>The catalogue says nothing on this page about inspecting the hose, the nozzle or the dispenser after a drive-off. Reconnecting by hand puts the hose back together. It does not show that nothing else was damaged.</p>
<h2>The versions</h2>
<table><thead><tr><th>Type number</th><th>Thread</th><th>Body</th></tr></thead><tbody>
<tr><th>ARK 19.3</th><td>¾" NPT female</td><td>Bronze</td></tr>
<tr><th>ARK 19.4</th><td>¾" BSP female</td><td>Bronze</td></tr>
<tr><th>ARK 19.M30</th><td>M 30 x 1.5 left-hand male</td><td>Bronze</td></tr>
<tr><th>ARK 19.3 SS</th><td>¾" NPT female</td><td>Stainless steel</td></tr>
<tr><th>ARK 19.M30 SS</th><td>M 30 x 1.5 left-hand male</td><td>Stainless steel</td></tr>
</tbody></table>
<p class="meta">From ELAFLEX catalogue pages 563 to 564, rev. 11.2022.</p>
<p>The ARK 19.3 is the one ELAFLEX names in its GG40 brochure. In every version the pressurised parts are brass, the balls stainless steel, the poppet acetal resin and the seals NBR. The published weight is about 1.05 kg.</p>
<h2>Two limits to check against the rest of the set</h2>
<table><thead><tr><th></th><th>ARK 19</th><th>What it joins</th></tr></thead><tbody>
<tr><th>Lowest temperature</th><td>-25 °C</td><td>LPG 16 S hose -30 °C; LPG 16 hose and ZVG 2 EURO UL -40 °C</td></tr>
<tr><th>Flow</th><td>up to 50 L/min</td><td>GG40 up to 17 GPM, about 64 L/min</td></tr>
</tbody></table>
<p>On both lines the pull-away carries the lower published figure. The catalogue lists no low temperature version of the ARK 19 on this page. A site in a cold region, or one designing around the GG40's full flow, should ask ELAFLEX which figure governs the assembled set.</p>
<h2>Approval</h2>
<p>The catalogue cites TÜV certificate number TÜV.ST. BCD.007-06 and describes the ARK as built to EN 14678-1 and German safety rules, with 25 bar working pressure, 40 bar test pressure and burst above 100 bar.</p>""",
  faqs=[("""Where is the ARK 19 pull-away installed?""", """ELAFLEX's catalogue shows it between a short connection hose of 0.3 to 1.0 m and the long LPG hose of 3 to 5 m, with a lanyard fixing it to the stanchion or pump."""),
        ("""What is the difference between an ARK 19.3 and an ARK 19.4?""", """The thread. The ARK 19.3 has ¾ inch NPT female threads and the ARK 19.4 has ¾ inch BSP female threads."""),
        ("""How cold can an ARK 19 work?""", """Its published temperature range is -25 °C to +70 °C.""")],
  sources=["cat563", "cat116", "cat567", "gg40br"]),
]
