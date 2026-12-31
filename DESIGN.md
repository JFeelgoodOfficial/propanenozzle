---
name: Propane Nozzle
description: An independent news and reference publication about ELAFLEX autogas nozzles, set as a trade paper.
colors:
  green: "#0c4a36"
  green-2: "#083a2a"
  on-green: "#eff6f1"
  on-green-muted: "#b9d2c5"
  flag: "#f3b61f"
  on-flag: "#1c1602"
  paper: "#f2f4ef"
  surface: "#ffffff"
  tint: "#e2eae3"
  ink: "#14201b"
  muted: "#47574f"
  line: "#c4cdc6"
  rule: "#14201b"
  link: "#0a5a40"
  action: "#0c4a36"
  chart-ela: "#0c4a36"
  chart-other: "#7d8b84"
  chart-ref: "#b8860b"
  photo-ground: "#ffffff"
  green-dark: "#0b3a2b"
  green-2-dark: "#072a1f"
  paper-dark: "#0d1411"
  surface-dark: "#141d19"
  tint-dark: "#1a2620"
  ink-dark: "#e7ede8"
  muted-dark: "#a3b4ab"
  line-dark: "#2b3b33"
  rule-dark: "#e7ede8"
  link-dark: "#7fd1ae"
  action-dark: "#1c7655"
  chart-ela-dark: "#4fbf95"
  chart-other-dark: "#8a9a92"
  chart-ref-dark: "#f3b61f"
typography:
  display:
    fontFamily: "Libre Franklin, Franklin Gothic Medium, Helvetica Neue, Arial, sans-serif"
    fontSize: "clamp(2.1rem, 5.6vw, 4.4rem)"
    fontWeight: 900
    lineHeight: 0.98
    letterSpacing: "-0.035em"
  headline:
    fontFamily: "Libre Franklin, Franklin Gothic Medium, Helvetica Neue, Arial, sans-serif"
    fontSize: "clamp(1.95rem, 4.6vw, 3.05rem)"
    fontWeight: 900
    lineHeight: 1.04
    letterSpacing: "-0.03em"
  title:
    fontFamily: "Libre Franklin, Franklin Gothic Medium, Helvetica Neue, Arial, sans-serif"
    fontSize: "1.45rem"
    fontWeight: 800
    lineHeight: 1.15
    letterSpacing: "-0.015em"
  section-head:
    fontFamily: "Libre Franklin, Franklin Gothic Medium, Helvetica Neue, Arial, sans-serif"
    fontSize: "1.05rem"
    fontWeight: 900
    letterSpacing: "0.05em"
  body:
    fontFamily: "Source Serif 4, Georgia, Times New Roman, serif"
    fontSize: "1.12rem"
    fontWeight: 400
    lineHeight: 1.62
  standfirst:
    fontFamily: "Source Serif 4, Georgia, Times New Roman, serif"
    fontSize: "1.1rem"
    fontWeight: 400
    lineHeight: 1.55
  interface:
    fontFamily: "Libre Franklin, Franklin Gothic Medium, Helvetica Neue, Arial, sans-serif"
    fontSize: "16px"
    fontWeight: 400
    lineHeight: 1.55
  meta:
    fontFamily: "Libre Franklin, Franklin Gothic Medium, Helvetica Neue, Arial, sans-serif"
    fontSize: "0.84rem"
    fontWeight: 500
    lineHeight: 1.45
  label:
    fontFamily: "Libre Franklin, Franklin Gothic Medium, Helvetica Neue, Arial, sans-serif"
    fontSize: "0.86rem"
    fontWeight: 700
    lineHeight: 1
    letterSpacing: "0.04em"
  spec:
    fontFamily: "IBM Plex Mono, ui-monospace, monospace"
    fontSize: "0.98rem"
    fontWeight: 500
    lineHeight: 1.4
    fontFeature: "tnum"
rounded:
  none: "0px"
spacing:
  gutter: "20px"
  row: "16px"
  box: "18px"
  column-gap: "36px"
  section: "40px"
  footer-top: "72px"
components:
  masthead:
    backgroundColor: "{colors.green}"
    textColor: "{colors.on-green}"
    padding: "22px 20px 16px"
  nav-row:
    backgroundColor: "{colors.green-2}"
    textColor: "{colors.on-green}"
    typography: "{typography.label}"
    padding: "11px 0"
  position-band:
    backgroundColor: "{colors.green}"
    textColor: "{colors.on-green}"
    typography: "{typography.display}"
    padding: "34px 0 40px"
  answer-box:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    typography: "{typography.standfirst}"
    rounded: "{rounded.none}"
    padding: "18px 20px"
  view-box:
    backgroundColor: "{colors.tint}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.none}"
    padding: "16px 20px"
  view-label:
    backgroundColor: "{colors.flag}"
    textColor: "{colors.on-flag}"
    padding: "2px 8px"
  next-article-flag:
    backgroundColor: "{colors.flag}"
    textColor: "{colors.on-flag}"
    typography: "{typography.meta}"
    padding: "5px 10px"
  reference-note:
    backgroundColor: "{colors.tint}"
    textColor: "{colors.ink}"
    rounded: "{rounded.none}"
    padding: "14px 18px"
  chart-figure:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    rounded: "{rounded.none}"
    padding: "16px 18px 6px"
  table-head:
    backgroundColor: "{colors.tint}"
    textColor: "{colors.ink}"
    padding: "10px 12px"
  disclosure-row:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    rounded: "{rounded.none}"
    padding: "14px 16px"
  disclosure-row-hover:
    backgroundColor: "{colors.tint}"
  chat-strip:
    backgroundColor: "{colors.green-2}"
    textColor: "#ffffff"
    rounded: "{rounded.none}"
    height: "46px"
    padding: "0 18px"
  chat-strip-hover:
    backgroundColor: "{colors.green}"
  footer:
    backgroundColor: "{colors.green}"
    textColor: "{colors.on-green}"
    padding: "34px 0 96px"
---

# Design System: Propane Nozzle

## Overview

**Creative North Star: "The Trade Paper"**

The site is set like the front page of a trade newspaper that covers one subject. A bottle-green masthead carries the name in heavy capitals. Under it the page states its opinion in headline type, then shows the documents behind the opinion. The ground is a cool newsprint, the headlines are a heavy grotesque, and the reading text is a serif. Readers use it on a phone at a dispenser island in daylight or at a desk, so the default theme is light and the type is large.

Structure comes from rules and columns. A 4px black rule opens each section of the front page. 1px grey rules separate rows of facts, list items and table rows. Corners are square. There are no gradients and no motion beyond the native open and close of a disclosure row. Bordered boxes exist, but each one holds a single thing with a job: the short answer, a chart with its data, a labelled opinion, a reference note.

Color is spent in two places. Green is the committed color and owns the masthead, the navigation row, the position band, the footer and the chat strip. Yellow is a marker and appears on one thing per view. Everything a reader could check carries its source next to it, and the layout gives the source line the same standing as the figure.

**Key Characteristics:**
- Green masthead, position band and footer; cool newsprint ground between them.
- Libre Franklin at weights 700 to 900 for headlines and interface, Source Serif 4 for reading, IBM Plex Mono for specification values.
- Square corners, 1px rules between rows, 4px rules above sections.
- Yellow on one mark per view.
- Every chart prints its data table and source links inside the same figure.
- Light and dark themes, with a three-state toggle (Auto, Light, Dark) in the masthead.

## Colors

One green, one yellow, and a set of green-tinted neutrals. The frontmatter holds the values. Light values use the bare token name. Dark values use the same name with a `-dark` suffix.

### Primary
- **Bottle Green** (`green`): the masthead, the front page position band, the footer and the chat panel header. It is also the `action` color and the bar color for ELAFLEX figures in charts (`chart-ela`).
- **Deep Bottle Green** (`green-2`): the navigation row under the masthead, the chat strip, and the hover state of the theme toggle.
- **Masthead Paper** (`on-green`) and **Masthead Grey-Green** (`on-green-muted`): text on green. The muted one sets the strapline and the small footer lines.

### Secondary
- **Signal Yellow** (`flag`) with **Flag Ink** (`on-flag`): the marker. See the One Mark Rule.

### Tertiary
- **Maker Grey** (`chart-other`): chart bars for makers other than ELAFLEX.
- **Rule Ochre** (`chart-ref`): chart bars and dashed limit lines for a regulator or standard. In dark theme this takes the yellow value.

### Neutral
- **Cool Newsprint** (`paper`): the page ground.
- **Sheet White** (`surface`): the ground of tables, charts, the short answer box and disclosure rows.
- **Green Tint** (`tint`): table heads, chart bar tracks, the opinion box, reference notes, hover on disclosure rows.
- **Press Ink** (`ink`): body text and headlines. `rule` has the same value and draws the 4px section rules and the 2px border of the short answer box.
- **Muted Ink** (`muted`): dates, breadcrumbs, captions, fact labels, source lines.
- **Hairline** (`line`): every 1px rule and box border.
- **Link Green** (`link`): text links, underlined, 1px thick with a 3px offset. The underline goes to 2px on hover.
- **Photo Ground** (`photo-ground`): product photos sit on white with a 1px hairline border in both themes, because the source photos are cut out on white.

### Dark theme
The dark theme follows the device setting unless the reader picks Light or Dark with the masthead toggle. The choice is stored as `data-theme` on the root element. The page ground becomes a near-black green (`paper-dark`) and the surfaces step up from it (`surface-dark`, `tint-dark`). Green fields get slightly darker (`green-dark`, `green-2-dark`). Text on green, the yellow marker and its ink do not change. Links and ELAFLEX chart bars switch to light greens (`link-dark`, `chart-ela-dark`) so they hold contrast on the dark ground. Section rules become light because `rule-dark` follows `ink-dark`.

### Named Rules
**The One Mark Rule.** Yellow marks one static thing per view: the next-article date on the front page and news index, or the "Our view" label in an article. Outside that, yellow appears only as a response to the reader: the focus outline (3px, 2px offset), text selection, the skip link, the underline under a hovered or current navigation link, and the underline of a hovered headline link.

**The One Green Rule.** Green fills full-width bands only: masthead, navigation row, position band, footer, chat strip. It does not fill boxes inside the article column.

## Typography

**Display Font:** Libre Franklin (with Franklin Gothic Medium, Helvetica Neue, Arial)
**Body Font:** Source Serif 4 (with Georgia, Times New Roman)
**Label/Mono Font:** IBM Plex Mono (with ui-monospace), weight 500

**Character:** A heavy newspaper grotesque over a plain reading serif. The sans carries everything a reader scans. The serif carries everything a reader reads through. The mono face is reserved for values copied from a maker's document.

### Hierarchy
- **Display** (900, clamp(2.1rem, 5.6vw, 4.4rem), 0.98, -0.035em): the position statement on the front page, at most 21 characters wide per line. The wordmark uses the same weight and tracking in capitals at clamp(2rem, 6.2vw, 4.1rem).
- **Headline** (900, clamp(1.95rem, 4.6vw, 3.05rem), 1.04, -0.03em): article and reference page titles. The lead article headline on the front page and the two nozzle names use the same weight one step smaller.
- **Title** (800, 1.45rem, 1.15, -0.015em): section headings inside an article. News list headlines are 800 at 1.3rem. Third-level headings are 700 at 1.12rem.
- **Section head** (900, 1.05rem, 0.05em, uppercase): front page section headings, each sitting 14px under a 4px rule.
- **Body** (400, 1.12rem, 1.62): article paragraphs, lists and definitions in Source Serif 4, with a maximum line length of 70ch. The opening paragraph of an index page is 1.22rem.
- **Standfirst** (400, 1.1rem, 1.55): the summary under the lead headline and the text of the short answer box, in Source Serif 4. The qualifier under the position statement is 1.14rem.
- **Interface** (400, 16px, 1.55): the base for tables (0.95rem), notes (0.98rem), shelf links and the chat.
- **Meta** (500, 0.84rem, 1.45): dates, topics, breadcrumbs and source lines, in muted ink.
- **Label** (700, 0.86rem, 0.04em, uppercase): navigation links. Table column heads are 700 at 0.82rem with 0.03em tracking. "Read the article" links are 700 at 0.9rem.
- **Spec** (IBM Plex Mono 500, 0.98rem, 1.4, tabular figures): values in fact lists and table cells that hold a published number or part code.

### Named Rules
**The Three Voices Rule.** Sans is for headlines, navigation, tables, captions and metadata. Serif is for sentences meant to be read in sequence. Mono is for a value taken from a source document. A value does not go in mono unless a document says it.

**The No Label Above Rule.** A headline stands without a small label over it. Topic and date go under the headline in the meta line. Uppercase is used for navigation, front page section heads, table column heads and the pager, all of which are headings or controls in their own right.

## Layout

The page is a single centered column up to 1180px wide with 20px side padding. Article, guide and reference pages narrow to 800px, and running text inside them is held to 70ch. Tables, charts and disclosure rows use the full 800px.

The front page stacks full-width sections with 40px between them. Each section opens with a 4px rule and an uppercase heading. Inside, it uses unequal columns: the lead article is 5 to 6 with a 36px gap (text left, chart right), and the two nozzles are 7 to 5 divided by a 1px vertical rule with 32px of padding on each side. The reference shelf is a two-column text list with a 40px gap. Lists of articles and upcoming dates are single columns of rows separated by 1px rules, capped at 78ch.

The masthead is a three-part row: wordmark, strapline, theme toggle, aligned to the baseline. The navigation row sits under it on the darker green. The footer has a 72px top margin and 96px of bottom padding so the fixed chat strip never covers the last line.

Breakpoints:
- At 860px and below, the lead and the nozzle pair become one column, the vertical rule between the nozzles becomes a horizontal one, and the shelf becomes one column.
- At 640px and below, the strapline drops under the wordmark and the navigation gaps tighten.
- At 560px and below, chart labels move above their bars, bar tracks drop from 28px to 22px, and upcoming-article rows stack date over title.
- Tables scroll sideways inside their own box. Grid children are allowed to shrink so a wide table cannot push the page sideways.

## Elevation & Depth

The system is flat. Depth is shown by ground color (newsprint, white sheet, green tint) and by rules. Nothing on a page casts a shadow.

### Shadow Vocabulary
- **Chat panel** (`box-shadow: 0 10px 30px rgba(0,0,0,.25)`): the open chat panel floats over the page and is the only element with a shadow.

### Named Rules
**The Flat Page Rule.** Page content never takes a shadow. Only an overlay that covers content may have one.

## Shapes

Corners are square (0px radius) on boxes, tables, charts, photos, flags and the chat strip. Form comes from lines in three weights. A 1px hairline separates rows and outlines boxes. A 2px ink border marks the short answer box. A 4px ink rule opens a front page section and the pager at the end of an article. The current navigation link has a 3px yellow underline. Chart bars are plain rectangles. A dashed outline or a dashed vertical line in a chart means a bound or a limit and is not decoration.

## Components

### Masthead and navigation
- **Masthead:** green band. The wordmark is uppercase Libre Franklin 900 in masthead paper and turns yellow on hover. The strapline is 500 at 0.92rem in the muted green-grey, at most 34ch wide.
- **Navigation row:** darker green band with a faint light line on top (1px, white at 14 percent). Links are uppercase labels in masthead paper with 11px vertical padding and a 3px transparent bottom border that turns yellow on hover and on the current page.
- **Theme toggle:** an outlined button in the masthead with a 16px inline icon and the word Auto, Light or Dark. 1px border in the muted green-grey, transparent ground, darker green on hover.

### Position band
The front page opens with a green band directly under the navigation. It holds the display headline and a short serif paragraph that says the headline is an opinion. It appears on the front page only.

### Short answer box
A white box with a 2px ink border and 18px by 20px padding, placed under the title and meta line of every article and reference page. It starts with "Short answer:" in sans 800 and continues in serif.

### Opinion box
A tinted box with a 1px hairline border. It starts with the "Our view" label: yellow ground, flag ink, sans 800 at 0.76rem, uppercase, 0.06em tracking, 2px by 8px padding. The build adds the label to every paragraph marked as the site's view.

### Next-article flag
An inline yellow block with flag ink, sans 700 at 0.84rem, 5px by 10px padding. It states the date of the next article. It appears once per page, on the front page or the news index.

### Fact list
Rows of label and value divided by 1px hairlines. The label is sans 500 at 0.86rem in muted ink, in a column up to 11rem wide. The value is IBM Plex Mono 500 at 0.98rem. A source line in the meta style follows the list.

### Tables
White ground, 1px hairline border, 10px by 12px cells, hairline between rows, tabular figures. Column heads sit on green tint in uppercase sans 700 at 0.82rem. Row heads are sans 700. The caption is left aligned, 700, with a hairline under it.

### Chart figure
A white figure with a 1px hairline border. From top to bottom: a caption with the title and unit in sans 800 and a muted note; horizontal bars; a data table with the columns "Nozzle or rule", "Published figure" and "Source". Each bar row has a right-aligned label, a tinted track 28px high, and the value in sans 800.
- **Bar colors:** green for ELAFLEX, grey for other makers, ochre for a regulator or standard.
- **Upper bounds:** a bar for a "less than" figure is filled at 28 percent with a 2px dashed outline, and the caption explains it.
- **Limits:** a reference limit is a 2px dashed ochre vertical line across the tracks, with a muted line of text under the bars that names it.
- **Text:** the caption states that figures are the makers' own published numbers. The bars carry an accessible label that points to the table.
- **Build rule:** charts are drawn at build time as HTML with no script. The build stops if a figure is unverified or has no source, or if the bars mix units.

### Disclosure rows
Native `details` elements for quick answers. White ground, 1px hairline border, 8px apart. The summary is sans 700 with 14px by 16px padding and takes the green tint on hover. The answer is serif at 1.05rem.

### Reference note
A tinted box with a 1px hairline border and sans text at 0.98rem. It states what kind of page this is and where its figures come from.

### Article and shelf lists
- **News list:** rows divided by hairlines. Headline in sans 800 at 1.3rem with no underline at rest, a 3px yellow underline on hover, a serif description, and a meta line.
- **Upcoming list:** date column 6.5rem wide in tabular figures, title beside it, muted, hairline between rows.
- **Shelf:** two columns of links in sans 700 with a muted one-line description under each and a hairline under each item. The link underline is hairline grey at rest and yellow at 3px on hover.
- **Pager:** two links under a 4px rule at the end of an article, each with a small uppercase "Earlier" or "Later" above the title.

### Photos
Product photos span their column on a white ground with a 1px hairline border. In an article the caption sits under the photo in muted sans at 0.88rem and credits the document the photo came from.

### Footer
A green band. The first paragraph is the disclosure, set at 1rem in sans 500 in masthead paper, at most 74ch wide. The link line and the photo credit follow at 0.88rem in the muted green-grey. Footer links turn yellow on hover.

### Chat strip
A fixed bar across the bottom of every page, 46px high, darker green with white sans 700 text at 15px and square corners. It reads "Ask about these nozzles". It lightens to bottle green on hover. Pressing it opens a panel anchored at the bottom right, up to 380px wide and 540px high, with a square outline, a green header and the one shadow in the system. On viewports 1600px and wider the bar becomes a button in the bottom right corner.

### Legacy exception: the /gg20/ page
The GG20 reference page is built from its own older template because it carries the part-number builder. The build swaps in the shared masthead and footer, removes the template's own color tokens so the shared ones apply through alias names, and replaces its old sans with Libre Franklin. Its internal layout and component styles are its own and are not part of this system. Do not copy patterns from that page into new pages.

## Do's and Don'ts

### Do:
- **Do** keep corners square (0px) on boxes, tables, charts, photos and flags.
- **Do** separate rows with 1px hairlines and open front page sections with a 4px ink rule.
- **Do** use yellow for one static mark per view, and for focus, selection and hover underlines.
- **Do** set headlines, navigation, tables and metadata in Libre Franklin, reading text in Source Serif 4, and published specification values in IBM Plex Mono 500.
- **Do** put the data table and the source links inside the same figure as every chart.
- **Do** put the short answer box directly under the title and meta line of an article or reference page.
- **Do** label opinion with the "Our view" label inside a tinted box.
- **Do** hold running text to 70ch and the article column to 800px.
- **Do** define every new color for both themes, and leave product photos on white in both.
- **Do** keep the disclosure as the first paragraph of the footer at body size.

### Don't:
- **Don't** put a small label above a headline. Topic and date go in the meta line under it.
- **Don't** lay content out as a grid of cards. Use ruled rows, a two-column text list, or unequal columns divided by a rule.
- **Don't** publish a chart without its data table and source, or with bars in mixed units.
- **Don't** use yellow for a second static mark in the same view, or as a fill for a box or a band.
- **Don't** fill a box inside the article column with green.
- **Don't** add gradients, shadows on page content, or animation.
- **Don't** set a value in mono unless it comes from a source document.
- **Don't** take layout or component patterns from the /gg20/ page.
