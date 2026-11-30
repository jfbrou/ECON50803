# ECON 50803 — Environnement macroéconomique (MBA, HEC Montréal)

## Next-semester working copy

This checkout is the `next-semester` branch. Revise Sessions 1 and 2 here, in
`slides/s1/s1.tex` and `slides/s2/s2.tex`, and build each PDF from its session directory. The sibling `ECON50803`
checkout on `main` is the official current-semester version: do not edit or
build there as part of next-semester work.

- Keep edited sources, regenerated figures, tables, and PDFs inside this
  worktree. `slides/figures` is an independent directory, not a link to the
  official figures.
- Preserve the main-only guards in `.github/workflows/build-slides.yml`.
  Never merge or push draft revisions to `main` until explicitly authorized.
- Sessions 1 and 2 use the versioned `latex-common` directory inside this worktree.
  Do not edit the external sibling `latex-common` or `plot-common` repositories
  for draft work. The plotting helper may be imported read-only; implement any
  draft-specific adjustments here instead.
- Ignored links in `slides/data` point to existing Dropbox source data. Treat
  them as read-only inputs. Put new or refreshed datasets in a separate Dropbox
  `ECON50803-next-semester` location and link them locally; never overwrite the
  current-semester source data through a shared link.
- `.env` is an ignored local copy. Never print or commit its contents.

## Project Overview

New MBA macroeconomics course taught in **French** by Professor Jean-Félix Brouillette. The course adapts and improves upon Nicolas Vincent's existing French-language MBA course (ECON50800, last taught Fall 2025) combined with elements from the undergraduate course ECON20852.

**Key design principles:**
- LaTeX Beamer slides (Vincent uses PowerPoint)
- Sleek, business-oriented visual style (not academic)
- Updated to 2026 data and events
- Combines MBA-level framing with undergraduate analytical depth

## Course structure, paths and builds

Use [README.md](README.md) for the six current séance titles, the five exercise sets, term codes, lowercase paths, and compilation commands. The main decks are in `slides/s1/` through `slides/s6/`. Each deck reads the shared `slides/preamble.tex` and `slides/latexmkrc`. Exercise sources and both PDF editions are in `exercices/`.

The five-theme closing roadmap in `slides/preamble.tex` deliberately uses the short S1 title « Mesurer l’économie ». S6 is a separate deck on international trade and the open economy. Match the titles on the exercise covers to the full titles in the decks.

GitHub Pages builds on pushes to `main`. Its workflow compiles all six decks and passes the fresh output to `.github/pages/build.py`. The public collection includes the ten precompiled exercise PDFs, the labelled articles, and both distributed project URLs. Local assessments, reference archives and draft fiches are private. Keep existing Dropbox targets and their local exclusions when moving inputs.

## Nicolas Vincent's 2025 Slides (Reference Material)

**Location:** `/Users/jfbrou/Dropbox/MBA 2025/`

### Directory structure:
- `Diapos - MBA temps plein A2025/` -- All 6 session PPTX files (updated Oct 2025)
  - `MBA_2025_séance1_nv_v1.pptx` through `MBA_2025_séance6_nv_v1.pptx`
- `Séance 1/` through `Séance 6/` -- Individual session folders with:
  - PDF versions, PPTX versions, "material only" versions
  - Some folders have lecture recordings (MP4)
  - Some have supplementary articles (e.g., hot-charts, WSJ articles)
- `À changer pour 2025.docx` -- Vincent's notes on what to change for 2025
- `À changer pour 2026.docx` -- Vincent's notes on what to change for 2026
- `Examen/` -- Past exams
- `Quiz/` -- Quiz materials
- `Chine/` -- China case study materials
- `Notes et équipes/` -- Grading and team info

### Vincent's 2025 Session 1 structure (63 slides):
1. **Intro/Vue d'ensemble** (slides 1-12): Title, what is macro, why care, headlines collage, current events narrative (pandemic → inflation → rate response → tariffs → uncertainty → long-term growth)
2. **Organisation du cours** (slides 13-22): Objectives, agenda, teaching team, personal slides (Bank of Canada role), grading, materials
3. **Mesurer la production et les prix** (slides 23-54):
   - GDP definition, 3 approaches, expenditure components, NX explanation
   - Numerical exercises (updated to 2025/2026)
   - GDP decomposition by country (2023 data)
   - Can we trust GDP? (China transparency, US data integrity, night lights)
   - Real vs nominal GDP, GDP growth rate
   - **NEW in 2025:** Canada vs US GDP per capita (declining living standards), GDP contraction Q2 2025, tariff impact on exports, data integrity (Trump fired BLS head, jobs revisions)
   - Inflation definition, CPI, Bank of Canada target
   - **NEW in 2025:** Carbon tax removal impact, core inflation detail, online price collection (Cavallo et al. tariff tracker)
4. **Comparer les PIB des pays** (slides 55-63): Market exchange rates vs PPP, China vs US, Big Mac Index

### Key differences from 2021 version:
- Course code changed to ECON50803
- Agenda reduced from 6 to 5 topics
- Major new content on Trump tariffs (FT progression chart, employment impacts, GDP contraction)
- New content on data integrity (BLS firing, jobs revisions)
- New Canada vs US GDP per capita comparison
- Carbon tax removal impact on CPI
- Online price tracking (PriceStats tariff tracker)
- Vincent is now external deputy governor of the Bank of Canada
- Updated figures: IMF WEO July 2025, GDP decomposition 2023, CPI through 2025

## Beamer Template Conventions (preamble.tex)

### Colors
- `HECnavy` (#002855): Primary color -- titles, headings, structure
- `HECgreen` (#26d07c): Accent -- section divider rules, key insights
- `HECcoral` (#ff585d): Alert/warning accent
- `HECgray` (#94A3B8): Secondary text, sub-bullets, footer
- `HEClightgray` (#F1F5F9): Background for definition boxes

### Custom slide types
- `\titleframe` -- Title slide with navy sidebar
- `\sectionframe{Title}` -- Full-navy section divider
### Custom box environments (all use `arc=8pt` rounded corners)
- `\begin{keyinsight}[title]` -- Green accent, for key economic insights (default: "Point clé")
- `\begin{bizimplication}[title]` -- Navy accent, for business relevance (default: "Implication d'affaires")
- `\begin{warning}[title]` -- Coral accent, for important caveats (default: "Important")
- `\begin{defbox}[title]` -- Gray background, for definitions (default: "Définition")
- `\begin{exercise}[title]` -- Coral accent, for exercises (default: "Exercice")

### Slide layout tips
- Use `[t]` frame option for slides with columns or variable content
- Use `\small` or `\footnotesize` when content is dense
- Placeholder figures use gray `tcolorbox` with `arc=8pt` (rounded corners) and a centered italic label
- Footer shows "ECON 50803 | Environnement macroéconomique" + slide number
- `\graphicspath{{../figures/}}` -- Set in preamble
- TODO comments mark figure placeholders that need actual images

## How to Adapt Vincent's Slides for Each Session

### General approach:
1. **Read the Vincent PDF** for the relevant session(s)
2. **Keep the core pedagogical structure** -- Vincent's flow is well-tested with MBA students
3. **Update data to 2026** -- Check if figures/examples reference outdated years
4. **Add depth from ECON20852** where appropriate -- more analytical rigor, additional exercises
5. **Use Beamer boxes** to highlight key insights, business implications, and warnings
6. **Add figure placeholders** with detailed TODO comments specifying source and content
7. **Maintain business framing** -- every concept should connect to business decisions

### What to keep from Vincent:
- Headlines/news hook at the start of relevant sections
- Numerical GDP accounting exercises
- Multi-country GDP decomposition charts
- "Can we trust GDP?" narrative (China + night lights)
- PPP / Big Mac Index for cross-country comparison
- The "not technical, not abstract, not ideological" positioning

### What to add beyond Vincent:
- More explicit connection of concepts to business decisions (bizimplication boxes)
- Clearer key insights (keyinsight boxes) after each major concept
- Definitions in structured defbox environments
- "Before next class" reading suggestions

### What to omit from Vincent:
- Personal slides (teaching team photos, "Mon autre vie", Bank of Canada role)
- Course logistics slides (grading, ZoneCours) -- handle these separately
- Redundant agenda slides between each sub-section

## Adaptation history

The following counts and descriptions record earlier teaching versions. The README lists the current deliverables.

### Session 1 (completed)
- 79 pages, covers GDP + inflation + living standards + 2026 landscape
- Adapted from Vincent Séance 1 (minus growth section, which moves to S2)
- Added: data integrity slides, Canada vs US GDP per capita, tariff impact slides, core inflation slide, PriceStats tariff tracker
- 26 matplotlib figures generated by `figures_s1.py`

### Session 2 (completed)
- 70 pages, 8 sections covering long-term growth + Canada productivity + environment
- Narrative: Data → Puzzle → Theory (inductive). Show empirical facts first (A dominates), build puzzle ("why can't we just invest in K?"), then light Solow.
- Next-semester per-capita decomposition uses Y/N = A (K/L)^alpha (L/N), with alpha = 1/3. Growth contributions use annual log differences; do not reintroduce the removed K/Y discussion.
- Next-semester section 6 (growth and environmental consequences) is commented out, including its outline entries. Its poverty and life-expectancy figures are retained in the introduction immediately after the Shanghai/Seoul sequence.
- Section 1: Production function (black box, Cobb-Douglas, diminishing returns, constant returns)
- Section 2: Growth decomposition — Solow accounting, capital per worker, Canada vs US, Asian tigers, miracle vs stagnation
- Section 3 (new): Development accounting — scatter plots ((K/L)^alpha, L/N, A vs Y/N), Hall & Jones bar chart
- Section 4: Limits of capital (Solow lite) — puzzle transition, bio, WW2 recovery, bathtub, conclusion
- Section 5: Convergence (US states, OECD, global, Korea satellite, institutions)
- Section 6: True engine of growth — productivity, non-rivalry, institutions, TFP slowdown
- Section 7 (new vs Vincent): Canada productivity puzzle
- Section 8 (new vs Vincent): Growth and environment — Kaya identity, decoupling
- 23 matplotlib figures generated by `figures_s2.py` (PWT 11.0 through 2023 for next-semester growth, development and convergence figures)
- Static images: `shanghai_1987.png`, `shanghai_2013.png`, `terminator.png`, `solow.png`, `italy_1.png`, `italy_2.png`, `korea_satellite.png`, `shenzhen_before_after.jpg`, `advisors.png`

### Session 3 (completed)
- 47 pages, 5 sections covering labor market + inequality + AI
- Section 1: Labor market indicators (3 categories, 3 ratios, US data, survey methodology, unemployment limits)
- Section 2: Simple supply-demand model with TikZ diagrams (supply, demand, equilibrium, two horizons)
- Section 3: Applications — women's participation, aging, immigration SR/LR (capital adjustment mechanism), male participation decline, unemployment costs
- Section 4: Inequality — within-country trends, elephant curve, skill-biased tech change, skill premium, China shock, institutional erosion, Gatsby curve, labor share decline
- Section 5: AI and future of work — historical parallels, routine vs non-routine tasks, winners/losers, capital vs labor (Moll et al.), policy responses
- 6 matplotlib figures generated by `figures_s3.py`
- 7 static images copied from ECON20852: `inequality_within_countries.png`, `elephant.png`, `china_shock.png`, `gatsby.png`, `routine_vs_nonroutine_jobs.jpg`, `labor_share_canada_usa.png`, `jobs_report_response.png`

### Departures from Vincent (S2-S3)

| What | Vincent | Our version | Why |
|------|---------|-------------|-----|
| Per-capita decomposition | K/L based | K/L based (next-semester revision) | Intuitive capital-per-worker framework; accounting contributions do not identify causality |
| Development accounting | Absent | 5 slides with scatter plots (S2 Sec 3) | Shows A dominates both over time AND across countries |
| Solow model depth | ~10 heavy slides | 8 slides, light on model, rich on story | MBA students need intuition, not equations |
| Solow applications | China slowing, China debt, capital destruction | Cut (4 slides removed) | Redundant with Section 4 conclusion |
| Canada productivity | Absent | 5 slides in S2 Sec 7 | Critical for Canadian MBA students |
| Environment/Kaya | Absent | 4 slides in S2 Sec 8 | Modern growth must address sustainability |
| Labor market model | Full supply/demand with micro-foundations (Vincent S3) | Intuitive 5-slide version, no Lagrangian | MBA-appropriate depth |
| Immigration LR adjustment | Absent | 2-slide SR/LR analysis with TikZ | Capital adjustment is the key Solow insight applied to labor |
| Inequality depth | 2 slides in Vincent S3 | 8 slides with 3 explanations + Gatsby curve | Drawing from ECON20852 S5 |
| AI section | Absent in Vincent | 5 dedicated slides | Most current topic for MBA students |
| Vincent S3 sl.1-40 (growth/productivity) | In Vincent's S3 | Already covered in our S2 | Clean separation: growth in S2, labor in S3 |

### Session 4 (completed)
- 62 pages, 4 sections covering business cycles + DA-OA model + recession anatomy
- Section 1: Cyclical facts — GDP growth, unemployment, confidence, yield curve, Phillips curve
- Section 2: Trend and fluctuations — HP filter, output gap, potential GDP
- Section 3: DA-OA model — aggregate demand, aggregate supply, equilibrium, shifts, demand vs supply shocks
- Section 4: Anatomy of a recession — spark/transmission/fuel/firewall framework, COVID case study, Iran oil shock (2026) case study
- 14 matplotlib figures generated by `figures_s4.py`
- Ends with promise: "Séance 5 : Politique monétaire et budgétaire"

### Session 5 (completed)
- 62 pages, 6 sections covering monetary policy + fiscal policy + public debt
- Section 1: Comment combattre les récessions? — bridge from S4, two tools (monetary/fiscal), automatic stabilizers, supply shock dilemma
- Section 2: La politique monétaire conventionnelle — BoC mandates, 2% target, overnight rate, corridor system, transmission mechanism, expansionary/restrictive policy
- Section 3: Défis et limites — delays, 2021-22 policy error, credibility, Phillips curve (SR/LR), Taylor rule intuition, ZLB
- Section 4: Politique monétaire non conventionnelle — forward guidance, QE/QT, BoC balance sheet, negative rates, CBDC
- Section 5: La politique budgétaire — G/T channels, multiplier effect (worked example), multiplier debate, CERB/PCU, American Rescue Plan, austerity, monetary vs fiscal comparison table
- Section 6: La dette publique — deficit vs debt, r < g condition, debt trap, Canada assessment, credibility risk
- 8 matplotlib figures generated by `figures_s5.py` (Valet, FRED)
- Adapted from Vincent S5 slides 25-76 (skipped slides 6-24 which overlap with our S4)
- Added from ECON20852 S11: Phillips curve, Taylor rule, ZLB/liquidity trap, forward guidance, QE balance sheet, fiscal multiplier debate

### Departures from Vincent (S4-S5)

| What | Vincent | Our version | Why |
|------|---------|-------------|-----|
| DA-OA in S5 | 18 slides (sl.6-24) | Skipped entirely | Already covered in our S4 |
| Pandemic case study in S5 | Full replay | Brief callback only | S4 has the full version |
| Phillips curve | Absent | 2 slides (SR + LR) | Key concept for understanding MP limits |
| Taylor rule | Absent | 1 slide, intuition only | Helps students understand systematic MP |
| ZLB / liquidity trap | 1 brief mention | 2 slides | Critical post-2008 concept |
| Forward guidance / dot plot | 1 slide | 2 slides | Students see Fed communication in headlines |
| QE depth | 3 slides | 3 slides + BdC balance sheet figure | Canadian focus with data |
| Fiscal multiplier | 1 slide | 3 slides with worked example + debate | Drawing from ECON20852 |
| Austerity | Absent | 1 slide (Greece case) | Timely given global fiscal debates |
| Debt sustainability | 3 conceptual slides | 4 slides with r < g framework + figure | More analytical |
| American Rescue Plan | Absent | 1 slide | Most debated fiscal expansion in recent history |
| Iran oil shock | Absent | Callback from S4 | Illustrates supply shock dilemma for policy |

### Session 6

- The deck covers trade openness, saving and investment, global imbalances, tariffs and geoeconomics. Its source and PDF are in `slides/s6/`.

## Exercise Handouts

### Architecture
- **Shared preamble** (`exercices_preamble.tex`): article class, Fira Sans, HEC colors, answer toggle, custom commands
- **Answer toggle**: compile with `\def\showanswers{1}` to show green answer boxes; without it, answers are excluded via `\excludecomment{reponse}`
- **Title page**: `\exercisetitlepage{session}{title}` generates a styled cover with navy sidebar, shows "AVEC SOLUTIONS" or "SANS SOLUTIONS"

### Custom commands
- `\qcm{question text}` — numbered multiple-choice question (counter: `qcmcounter`)
- `\choix{\item A \item B ...}` — answer choices (a/b/c/d with gray labels)
- `\vfi{statement}` — numbered VFI question with italic "Vrai, faux ou incertain?" prefix (counter: `shortcounter`)
- `\shortq{question}` — numbered short-answer question (counter: `shortcounter`)
- `\begin{reponse}...\end{reponse}` — green answer box (only shown when `\showanswers` defined)

### Page break handling
- `\qcm` uses `\needspace{12\baselineskip}` to keep question+answer together
- `\vfi` uses `\needspace{10\baselineskip}`
- `reponse` box is NOT breakable and has `\nopagebreak` before it, ensuring it stays with its question
- Each `\section` forces a `\clearpage`

### Document structure convention
Each session exercise file has two sections:
1. **Questions à choix multiples** — MCQ questions with `\qcm`/`\choix`
2. **Vrai, faux ou incertain** — VFI questions with `\vfi`

### Session 1 exercises (completed)
- 18 MCQs + 12 VFIs covering GDP, inflation, living standards, PPP
- Topics: GDP definition and 3 approaches, expenditure components (C/I/G/NX), intermediate vs final goods, value added, real vs nominal GDP, GDP deflator, CPI/inflation, GDP per capita, PPP/Big Mac Index, GDP limitations as welfare measure
- Questions focus on conceptual understanding, not memorization
- Key content decisions:
  - Government capital investment (highways) accepted under both I and G (Canadian convention puts it under I per StatCan table 36-10-0104-01)
  - Tourism abroad: C↑ offset by M↑, net zero on domestic GDP
  - Inventory investment included in pizzeria profits (250$ = 150$ operating + 100$ inventory)
- 7 pages without solutions, 11 pages with solutions

### Exercise coverage
- Exercise handouts and solution PDFs are available for sessions 1-5.
- Session 3 includes the saving-investment and current-account exercises previously assigned to session 6.
- Session 6 has no separate exercise handout: its remaining trade-openness question was removed.
