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
<p>DISH and bayonet valves are European. DISH is often called the Italian coupling, and the bayonet type is the one ELAFLEX steers to the GG30: its ZVG 2 catalogue page says so in a note.</p>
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
]
