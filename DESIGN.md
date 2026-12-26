---
name: "Tinta, Emas, & Sejarah"
description: "Archival museum exhibition collage tracing how money reshaped art, sovereignty, architecture, and algorithmic markets."
colors:
  accent-intaglio: "#244236"
  accent-bronze: "#7A5B21"
  bg-gallery: "#F8F4EB"
  bg-alcove: "#EFE9DA"
  bg-paper-tag: "#FCFBF7"
  bg-vault: "#1E332B"
  ink-primary: "#1B1917"
  ink-secondary: "#4D463E"
  ink-muted: "#625A50"
  ink-on-vault: "#F6F2E8"
  ink-on-vault-sub: "#CBD6CF"
  rule-hairline: "#DDD6C6"
  rule-strong: "#B9B09E"
typography:
  display:
    fontFamily: "'Libre Caslon Display', Georgia, 'Times New Roman', serif"
    fontSize: "clamp(3.25rem, 6.5vw, 5.75rem)"
    fontWeight: 400
    lineHeight: 1.03
    letterSpacing: "-0.02em"
  headline:
    fontFamily: "'Libre Caslon Display', Georgia, 'Times New Roman', serif"
    fontSize: "clamp(2.35rem, 4.4vw, 3.85rem)"
    fontWeight: 400
    lineHeight: 1.08
    letterSpacing: "-0.02em"
  title:
    fontFamily: "'Libre Caslon Display', Georgia, 'Times New Roman', serif"
    fontSize: "clamp(1.9rem, 3.1vw, 2.75rem)"
    fontWeight: 400
    lineHeight: 1.2
    letterSpacing: "-0.015em"
  body:
    fontFamily: "'EB Garamond', Georgia, serif"
    fontSize: "1.25rem"
    fontWeight: 400
    lineHeight: 1.68
  label:
    fontFamily: "'Source Sans 3', 'Segoe UI', sans-serif"
    fontSize: "0.78rem"
    fontWeight: 600
    letterSpacing: "0.04em"
rounded:
  none: "0px"
  pin: "50%"
spacing:
  xs: "0.35rem"
  sm: "0.75rem"
  md: "1.25rem"
  lg: "2rem"
  xl: "5.5rem"
  gutter: "clamp(1.25rem, 4vw, 3.5rem)"
components:
  index-trigger:
    textColor: "{colors.ink-primary}"
    rounded: "{rounded.none}"
    padding: "0.4rem 0.25rem"
  index-trigger-hover:
    textColor: "{colors.accent-intaglio}"
  control-toggle:
    textColor: "{colors.ink-muted}"
    typography: "{typography.label}"
    rounded: "{rounded.none}"
    padding: "0.15rem 0.25rem"
  control-toggle-active:
    textColor: "{colors.accent-intaglio}"
  exhibition-ribbon:
    backgroundColor: "{colors.bg-paper-tag}"
    textColor: "{colors.ink-secondary}"
    rounded: "{rounded.none}"
    padding: "0.3rem 0.7rem"
  artifact-pin:
    backgroundColor: "{colors.bg-paper-tag}"
    textColor: "{colors.ink-primary}"
    typography: "{typography.label}"
    rounded: "{rounded.pin}"
    width: "2.1rem"
    height: "2.1rem"
  artifact-pin-selected:
    backgroundColor: "{colors.accent-intaglio}"
    textColor: "{colors.ink-on-vault}"
  specimen-callout:
    backgroundColor: "{colors.bg-paper-tag}"
    textColor: "{colors.ink-secondary}"
    rounded: "{rounded.none}"
    padding: "0.65rem 0.8rem"
  specimen-reader:
    backgroundColor: "{colors.bg-paper-tag}"
    textColor: "{colors.ink-secondary}"
    rounded: "{rounded.none}"
    padding: "1.5rem 1.75rem"
  specimen-tab:
    textColor: "{colors.ink-muted}"
    rounded: "{rounded.none}"
    padding: "0.3rem 0.15rem"
  specimen-tab-selected:
    textColor: "{colors.accent-intaglio}"
  index-drawer:
    backgroundColor: "{colors.bg-gallery}"
    textColor: "{colors.ink-primary}"
    rounded: "{rounded.none}"
    padding: "2rem 1.75rem"
  archival-table:
    backgroundColor: "{colors.bg-alcove}"
    textColor: "{colors.ink-secondary}"
    rounded: "{rounded.none}"
    padding: "1rem 1.25rem 1rem 0"
---

# Design System: Tinta, Emas, & Sejarah

## Overview

**Creative North Star: "The Numismatic Cabinet & Broadsheet Gallery"**

This visual world treats the screen not as a fintech editorial blog or an interactive SaaS timeline, but as a quiet archival gallery wall inspired by museum monograph exhibitions (anchored to the Kunsthistorisches Museum Wien *Once in a Lifetime* composition). Transparent cutouts of Baroque oil paintings, intaglio currency engravings, limestone banking towers, and contemporary computer-vision terminals sit directly upon warm cotton-rag paper surfaces, separated only by fine `1px` ledger rules and museum wall placards. The interface recedes so historical artifacts carry the visual argument from the first viewport down through five chronological rooms.

Materiality and restraint govern both pace and motion. Surfaces reject rounded dashboard cards, decorative gradients, and floating drop-shadow grids in favor of razor-cut rectangular paper slips (`0px` radius), tabular historical numerals, and thin SVG specimen leader lines. Transitions move with unhurried curatorial poise (`--ease-museum: cubic-bezier(0.16, 1, 0.3, 1)`), while scroll-driven motion is reserved for a single narrative specimen—the counter-scrolling Amsterdam Wisselbank ledger visible solely through the pixel-masked tear across Vermeer's gaze—and stands down cleanly under `prefers-reduced-motion: reduce`. Where the initial surface brief proposed two typefaces and lighter accent hues, the shipped build deepens intaglio green (`#244236`) and coin bronze (`#7A5B21`) for accessible contrast on warm paper and introduces `EB Garamond` alongside `Libre Caslon Display` and `Source Sans 3` to sustain long-form bilingual reading (`ID / EN`).

**Key Characteristics:**
- Warm archival paper rooms (`#F8F4EB` and `#EFE9DA`) articulated by `1px` hairline (`#DDD6C6`) and structural ledger (`#B9B09E`) rules rather than card chrome.
- Three-tier curatorial typography pairing monumental `Libre Caslon Display` titles, `EB Garamond` essay prose, and tabular `Source Sans 3` museum wall placards.
- Transparent painting and currency cutouts grounded directly onto `1px` structural rules or full-bleed viewport edges so no cropped edge floats unanchored.
- Specimen inspection mechanics built from `1.1px` orthogonal-diagonal SVG leader lines, `#FCFBF7` ivory paper tags, and circular `50%` Roman-numeral artifact pins.
- Flat paper elevation across the entire exhibition, broken solely by a `-2.1deg` tilted status ribbon carrying the system's single soft shadow.

## Colors

The palette pairs warm rag-paper neutrals and iron-gall charcoal inks with two scarce numismatic pigments drawn from engraved banknotes and struck coinage.

### Primary
- **Intaglio Banknote Green** (`#244236`): Primary chromatic authority (`--accent-intaglio`), used for active artifact pins, active specimen reader tabs, chronological era numerals in chapter placards and ledger tables, `3.5px` SVG leader-line anchor dots, `:focus-visible` outlines, text selection highlights, and navigation hover states.

### Secondary
- **Struck Coin Bronze** (`#7A5B21`): Secondary metallic accent (`--accent-bronze`), reserved for historical era spans inside the Index catalog drawer, milestone dates in chapter ledger strips, and the counter-scrolling debtor/creditor line inside the Vermeer ledger aperture.

### Neutral
- **Warm Archival Paper** (`#F8F4EB`): Primary gallery wall canvas (`--bg-gallery`) across the opening poster foyer, prologue, alternating exhibition rooms, and Index drawer panel (and at `rgba(248, 244, 235, 0.94)` on the sticky gallery bar).
- **Exhibition Alcove Parchment** (`#EFE9DA`): Secondary tinted room canvas (`--bg-alcove`) alternating on Chapters I and III, the scholars' specimen stage, inline code readouts, and the Historical Ledger Overview table.
- **Specimen Tag Ivory** (`#FCFBF7`): Bright paper-slip surface (`--bg-paper-tag`) reserved for pinned curatorial notes, the tilted header exhibition ribbon, resting circular artifact pins, and the interactive specimen reader container.
- **Numismatic Vault Green** (`#1E332B`): Deep closing-room surface (`--bg-vault`) that grounds the exhibition colophon footer.
- **Iron-Gall Charcoal** (`#1B1917`): Primary high-contrast ink (`--ink-primary`) for display titles, essay lead paragraphs, active bilingual controls, table headers, resting pin borders, and `1.1px` SVG specimen leader strokes.
- **Walnut Essay Ink** (`#4D463E`): Warm reading ink (`--ink-secondary`) for long-form essay paragraphs, broadsheet columns, museum captions, callout notes, and table descriptions.
- **Aged Sepia Label** (`#625A50`): Muted metadata ink (`--ink-muted`) for `<dt>` specimen labels, inactive language/notes/tab buttons, and mobile secondary table metadata.
- **Vault Parchment** (`#F6F2E8`): Reverse light ink (`--ink-on-vault`) set over dark `--bg-vault` colophon surfaces and filled `--accent-intaglio` badges or pins.
- **Vault Celadon Subtext** (`#CBD6CF`): Softened reverse ink (`--ink-on-vault-sub`) for colophon body descriptions and link hover feedback on `--bg-vault`.
- **Gallery Hairline Rule** (`#DDD6C6`): Fine `1px` architectural divider (`--rule-hairline`) separating the sticky header bar, room transitions, Index drawer rows, and ledger table rows.
- **Ledger Structural Rule** (`#B9B09E`): Weightier `1px` rule (`--rule-strong`) used for chapter header baselines, cutout grounding plinths, drawer right borders, and specimen card frames.

### Named Rules
**The Scarce Ink Rule.** Intaglio green (`#244236`) and coin bronze (`#7A5B21`) act like engraved seals stamped onto paper—restricted to dates, active pins, tabs, leader anchor dots, and focus rings, never spread across large card backgrounds or decorative gradients.

**The Alternating Room Rule.** Long curatorial scrolls pace visual fatigue by alternating primary archival paper (`#F8F4EB`) with warm alcove parchment (`#EFE9DA`) from room to room, reserving deep vault green (`#1E332B`) strictly for the final colophon.

## Typography

**Display Font:** `Libre Caslon Display` (with `Georgia, 'Times New Roman', serif` fallback)
**Body Font:** `EB Garamond` (with `Georgia, serif` fallback)
**Label/Mono Font:** `Source Sans 3` (with `'Segoe UI', sans-serif` fallback; tabular figures via `font-variant-numeric: tabular-nums`)

**Character:** Monumental 18th-century book display serifs (`Libre Caslon Display`) establish curatorial gravity at poster scale, handing off to supple Old Style `EB Garamond` for sustained bilingual essay reading while crisp `Source Sans 3` handles wall placards, dates, and specimen indices without competing for literary voice.

### Hierarchy
- **Display** (`400`, `clamp(3.25rem, 6.5vw, 5.75rem)`, line-height `1.03`, letter-spacing `-0.02em`): Two-line centered exhibition poster title in the opening foyer (`text-wrap: balance`).
- **Headline** (`400`, `clamp(2.35rem, 4.4vw, 3.85rem)`, line-height `1.08`, letter-spacing `-0.02em`): Primary room and chronology section headings anchored above a `1px solid #B9B09E` baseline rule.
- **Title** (`400`, `clamp(1.9rem, 3.1vw, 2.75rem)`, line-height `1.2`, letter-spacing `-0.015em`): Prologue curatorial thesis (`max-width: 28ch`), stepping down to `1.9rem` for the Index drawer title, `1.75rem` for the colophon title, `1.65rem` for specimen detail headings, and `1.3rem` for catalog drawer room links.
- **Body** (`400`, `1.25rem` desktop / `1.125rem` below `640px`, line-height `1.68`): Long-form `EB Garamond` prose capped at `65ch` in single-column essays (`72ch`–`76ch` across two-column broadsheet bands), introduced in narrative rooms by an `--ink-primary` essay lead (`1.42rem`, line-height `1.52`).
- **Label** (`600` and `400`, `0.78rem`–`0.95rem`, letter-spacing `0.04em`–`0.05em`): `Source Sans 3` metadata across `<dt>` field headers (`0.78rem`, `600`), header controls (`0.78rem`), tilted ribbon (`0.8125rem`), callout cards (`0.85rem`), museum captions (`0.88rem`), chapter placards (`0.95rem`), and archival table cells (`0.95rem`).

### Named Rules
**The True-Cut Display Rule.** `Libre Caslon Display` ships as a single-weight (`400`) engraved display face; achieve hierarchy through generous scale (`clamp(2.35rem, 4.4vw, 5.75rem)`) and tight negative tracking (`-0.015em` to `-0.02em`), never through bold weights on display headings.

**The Tabular Chronology Rule.** Every historical date range (`600 SM – 2026`), ledger year, callout badge number, and quantitative market readout (`0.7324`, `1.0000`) enables `font-variant-numeric: tabular-nums` so numerals align cleanly across vertical columns and live language switches.

## Layout

All rooms share a single centered rail (`.gallery-wrap`, `max-width: 80rem`) padded by a fluid horizontal gutter (`--gutter: clamp(1.25rem, 4vw, 3.5rem)`). At the crown sits a sticky three-column museum bar (`min-height: 5.25rem`, tightening to `4.85rem` below `640px`, `grid-template-columns: 1fr auto 1fr`) holding the `Index` drawer trigger on the left, the four-line stacked curatorial title in the center, and the `ID / EN` switcher, `CATATAN` toggle, and tilted status ribbon on the right.

The first viewport (`min-height: calc(100svh - var(--bar-height))`) mirrors an exhibition poster: a `74rem` three-column stage centers the monumental title between symmetrical left subject metadata and right chronological bounds, while an edge-to-edge `0–100vw` collage frieze (`height: clamp(19rem, 48vh, 27.5rem)`) rises from the bottom edge. Below the foyer, narrative rooms establish a `5.5rem` top and `5rem` bottom vertical cadence and alternate spatial arrangements to match their artifacts:
- **Prologue:** Full-bleed `1px` ledger rule supporting George Washington's pointing engraving above an asymmetric `minmax(12rem, 16rem) 1fr` metadata-and-thesis grid with two-column broadsheet prose (`repeat(2, minmax(0, 1fr))`, `gap: clamp(1.5rem, 3.5vw, 3rem)`).
- **Rooms I & II (Annotated Plates):** Asymmetric split stages (`32.55rem 1fr` for Vermeer on the left; `1fr 33.75rem` for Franklin on the right) pairing coordinate-anchored SVG callout rails with `65ch` curatorial essays.
- **Room III (Paired Plinths):** Equal `1fr 1fr` bottom-aligned artifact plinths above a two-column broadsheet prose band (`max-width: 76ch`).
- **Room IV & Chronology:** Full-rail `64rem` interactive scholars' canvas above a `56rem` tabbed specimen reader, closing with an eight-row archival ledger table and colophon.

Responsive behavior steps cleanly across three breakpoints:
- **At `<=1120px`:** Split annotated plate stages (`vermeer-stage`, `franklin-stage`) stack into a single column with the annotated artwork centered above the essay.
- **At `<=960px`:** The hero poster stage places the title full-width above a two-column metadata row; the prologue grid, paired capital plinths, and two-column broadsheet prose collapse to single-column reading (`max-width: 65ch`).
- **At `<=640px`:** Body copy shifts from `1.25rem` to `1.125rem`; SVG leader lines hide (`display: none`) and are replaced by direct circular coordinate badges (`.plate-anchor`) overlaid on the artwork above stacked numbered cards; the four-column chronology table reflows into vertical ledger cards with a visually hidden `<thead>`.

## Elevation & Depth

This system is flat by conviction and builds spatial depth through tonal paper shifts, overlapping transparent cutouts (`z-index: 1` through `5`), alpha gradient masks, and crisp `1px` rules rather than drop-shadow elevation. Foreground Baroque clouds dissolve laterally via CSS `linear-gradient` masks, Vermeer's torn eye cavity reveals a recessed `#EFE9DA`-family ledger strip masked `1:1` by `assets/vermeer-eye-mask.png`, and the slide-over Index drawer dims the gallery with a flat charcoal scrim (`rgba(27, 25, 23, 0.36)`) bounded by a `1px solid #B9B09E` right edge.

### Shadow Vocabulary
- **Pinned Exhibition Ribbon** (`box-shadow: 0 4px 12px rgba(27, 25, 23, 0.09)`): Soft ambient paper shadow used exclusively on `.exhibition-ribbon` alongside `transform: rotate(-2.1deg)` so the status tag reads as an ivory paper slip pinned below the top-right controls.

### Named Rules
**The One-Shadow Ribbon Rule.** Every specimen card, reader panel, table, pin, and slide-over drawer sits completely flat on the paper plane (`box-shadow: none`); ambient shadow (`0 4px 12px rgba(27, 25, 23, 0.09)`) belongs exclusively to the tilted header exhibition ribbon.

## Shapes

The form language pairs razor-cut `0px` paper rectangles with circular `50%` specimen pins and `1px` architectural ledges:
- **Zero-Radius Paper Surfaces (`0px`):** Buttons, specimen callout notes, the interactive specimen reader, companion study frames, the tilted status ribbon, and the Index catalog drawer use crisp `90deg` corners with zero border-radius.
- **Circular Numismatic Pins (`50%`):** Rounded geometry appears only as true circles—`1.35rem` numbered callout badges, `1.55rem` mobile plate anchors, and `2.1rem` (`1.85rem` on mobile) Roman-numeral artifact pins.
- **Rule-Grounded Cutouts (`1px solid #B9B09E`):** Transparent historical figures never float as arbitrary rectangular crops; their bases either flush directly against a viewport edge (`x = 0` or the bottom hero frieze) or rest upon a `1px solid #B9B09E` horizontal rule (Washington's hands on the prologue ledge, Vermeer's bust line, and the skyscraper and dollar-highway caption rules).
- **Orthogonal-Diagonal Leader Lines (`1.1px`):** Desktop specimen annotations connect `3.5px`-radius `#244236` anchor dots on the artwork to side callout notes via crisp `1.1px` `#1B1917` SVG paths that travel horizontally before angling cleanly to the card rail.

## Components

Components feel like quiet curatorial instruments—printed paper labels, thin ruled dividers, and stamped circular pins that invite close inspection without competing with the artwork.

### Buttons
- **Shape:** Chromeless rectangular hit targets (`0px` radius) for text/icon controls; true circles (`50%` radius) for canvas inspection pins.
- **Header Triggers (`.index-trigger`, `.index-close`):** Transparent background, `--ink-primary` (`#1B1917`) `Source Sans 3` (`0.9rem`–`0.95rem`, `400`), `0.4rem 0.25rem` padding, paired with `1.4px`-stroke inline SVGs (`18x14` menu bars, `16x16` close cross). Hover shifts ink to `--accent-intaglio` (`#244236`) over `0.2s ease`.
- **State Toggles (`.lang-btn`, `.notes-toggle`):** Compact `0.78rem` uppercase controls (`0.15rem 0.25rem` padding, `0.05em` tracking) resting in `--ink-muted` (`#625A50`). Active language sets `--ink-primary` at weight `600`; active `CATATAN` reticle toggle shifts to `--accent-intaglio` (`#244236`).
- **Focus Treatment:** Global `:focus-visible` draws a crisp `2px solid #244236` outline with a `3px` offset across every interactive element.

### Chips
- **Exhibition Status Ribbon (`.exhibition-ribbon`):** `#FCFBF7` ivory background, `#4D463E` secondary ink, `Source Sans 3` `0.8125rem` (`0.75rem` on mobile), `0.3rem 0.7rem` padding, `0px` radius, rotated `-2.1deg` with `0 4px 12px rgba(27, 25, 23, 0.09)` shadow. Static archival status indicator, not an interactive pill.

### Cards / Containers
- **Corner Style:** Strictly square (`0px` radius).
- **Background:** `#FCFBF7` (`--bg-paper-tag`) for specimen callout notes and the interactive specimen reader; `#F8F4EB` (`--bg-gallery`) for companion thumbnail frames.
- **Shadow Strategy:** Completely flat (`box-shadow: none`), adhering to The One-Shadow Ribbon Rule.
- **Border:** `1px solid #B9B09E` (`--rule-strong`) on specimen callouts and reader panels; `1px solid #DDD6C6` (`--rule-hairline`) on companion study frames.
- **Internal Padding:** `0.65rem 0.8rem` for compact `.specimen-callout__note` cards; `1.5rem 1.75rem` for `.specimen-reader` (`max-width: 56rem`).

### Navigation
- **Sticky Gallery Header (`.gallery-bar`):** Translucent `#F8F4EB` (`rgba(248, 244, 235, 0.94)`), bottom `1px solid #DDD6C6` border inside the `80rem` rail, housing the left `Index` trigger, centered stacked `.museum-crest` (`0.75rem`, `0.1em` letter-spacing, `1.1` line-height), and right utility stack.
- **Index Catalog Drawer (`.index-drawer__panel`):** Left slide-over sheet (`width: min(100%, 31rem)`, `height: 100%`, `#F8F4EB` background, `1px solid #B9B09E` right border, `2rem 1.75rem` padding) animated via `transform 0.42s cubic-bezier(0.16, 1, 0.3, 1)` over a `rgba(27, 25, 23, 0.36)` backdrop, trapping keyboard focus and closing on `Escape`. Ordered room links (`.index-link`, `1rem 0.5rem` padding, `1px solid #DDD6C6` row dividers) stack a bronze tabular era (`0.78rem`, `600`), Caslon title (`1.3rem`), and medium subtitle (`0.85rem`), gliding `translateX(6px)` into `--accent-intaglio` on hover.
- **Specimen Reader Tabs (`.specimen-tabs` / `.specimen-tab`):** Horizontal flex strip (`0.88rem`, weight `600`, bottom `1px solid #DDD6C6` rail). Inactive tabs sit in `--ink-muted`; `.is-selected` shifts to `--accent-intaglio` with a `2px solid #244236` bottom border.

### Annotated Specimen Plates & Interactive Pins
- **Desktop Annotated Plate (`.annotated-plate`):** Coordinate grid (`17.8rem 13.5rem` for Vermeer; `13.5rem 19rem` for Franklin) bridged by an absolute `leader-svg` overlay (`1.1px` `#1B1917` path + `3.5px` `#244236` dot) pointing to `.specimen-callout` items topped with `1.35rem` circular intaglio number badges (`#244236` fill, `#F6F2E8` tabular text). Below `640px`, the SVG hides and `1.55rem` circular `.plate-anchor` badges (`1.5px solid #FCFBF7` ring) appear directly on the artwork coordinates.
- **Interactive Artifact Pins (`.artifact-pin`):** Positioned via `--pin-x` and `--pin-y` custom properties on the scholars' collage (`2.1rem` circle, `1.85rem` on mobile). Resting state uses `#FCFBF7` fill, `#1B1917` tabular Roman numerals (`0.78rem`, `600`), and a `1.5px solid #1B1917` border; hover and `.is-selected` invert to `#244236` fill and border with `#F6F2E8` ink and `scale(1.08)` over `0.25s cubic-bezier(0.16, 1, 0.3, 1)`. Toggling `CATATAN` (`[data-annotation]`) cleanly hides or reveals all pins, SVG leaders, and specimen readers across the exhibition.

### Archival Chronology Ledger Table
- **Desktop Table (`.archival-table`):** Full-width border-collapsed ledger (`Source Sans 3`, `0.95rem`, `min-width: 40rem`) set on `--bg-alcove` (`#EFE9DA`). Column headers (`0.82rem`, `600`, `0.04em` tracking) sit above a `1px solid #B9B09E` rule; body rows (`1rem 1.25rem 1rem 0` cell padding) divide via `1px solid #DDD6C6` rules, leading with an `8.5rem` tabular `--accent-intaglio` era column and `15rem` `--ink-primary` monetary-form column.
- **Mobile Reflow (`<=640px`):** `<thead>` clips accessibly out of sight and each `<tr>` converts into a vertical `1.15rem 0` ledger card separated by `1px solid #B9B09E`.

## Do's and Don'ts

### Do:
- **Do** terminate transparent collage cutouts directly on a `1px solid #B9B09E` structural rule (`--rule-strong`) or flush against a viewport boundary so cropped edges read as deliberate architectural ledges.
- **Do** keep every card, callout note, tab, button, and drawer sharp-cornered (`0px` radius), reserving `50%` circles strictly for numbered callout badges and interactive artifact pins.
- **Do** apply `font-variant-numeric: tabular-nums` to all historical eras, dates, catalog indices, and quantitative readouts (`0.7324`, `1.0000`).
- **Do** align chapter era and locus placards horizontally on the baseline beside `Libre Caslon Display` headings above a `1px solid #B9B09E` bottom border.
- **Do** honor `prefers-reduced-motion: reduce` by disabling scroll-driven collage parallax and collapsing CSS transition/animation durations to `0.01ms`.

### Don't:
- **Don't** apply `box-shadow` to specimen cards, reader containers, tables, pins, or drawers; reserve ambient shadow (`0 4px 12px rgba(27, 25, 23, 0.09)`) exclusively for the tilted header exhibition ribbon.
- **Don't** introduce rounded rectangle corners (`4px`–`16px`), pill buttons, decorative gradients, or frosted-glass cards that break the archival rag-paper illusion.
- **Don't** stack uppercase eyebrow kickers above display or chapter headings; place contextual metadata in flanking poster columns, side placard rails, or baseline-aligned chapter placards.
- **Don't** apply bold weights (`600`–`700`) to `Libre Caslon Display`, which is a single-weight (`400`) engraved display face and will trigger browser faux-bold synthesis.
