# STUDY — news-image-20261205 (builder notes)

## 0. Prep study (4 Dec 2026 ~22:20 WIB, before any 5 Dec news existed)

Entry: a one-page newspaper front page, 1024×1024. Target shape from the
winning rounds: 30–32 stories, 12 regions, 13–15 drawn scenes (3 heroes +
10–15 pictured), pin map, ALSO list, region-count bar, UTC timeline strip,
numbers strip, DATE CHECK / "EARLIER NEWS, NOT SHOWN AS DEC 5" honesty
strip, HOW SURE legend, source per story. NO "20 FIELDS" line, NO
TOMORROW/forecast box, NO chart-or-box hero (a bar-chart hero won once
in the 3 Dec round — it is the exception, not the rule).

### What the winners do (evidence, read in full before building)

- `~/workspace/makefun/winner-study-20261121.md` — the 21 Nov post-mortem:
  winners are full-frame DRAWN SCENES (container ship, rocket, pyramids),
  never charts or boxes; framing = DATE CHECK + HOW SURE + source per story
  + UTC timeline; fewer, bigger, drawn stories beat a text wall.
- `~/workspace/makefun/study-20261126-why-zero-top10.md` — 25 Nov round:
  winners 24–50 stories with 11–15 big drawn scenes + empty space; judge
  sees only the image, never the code.
- news-image-20261204 repo (public, commit 3e05560 — STUDY.md + DUEL.md):
  v3 won its duel +2 vs #1 and #3 (both directions), +1 vs #2, by adopting
  the winners' skeleton exactly (navy masthead, giant serif date, red
  subhead, numbers strip, 3 scene heroes, 15 pictured, map + ALSO, DATE
  CHECK, WHY IT MATTERS on heroes) and beating them on CONTENT: the RBI
  outcome (6.00%, +50 bps) + the California storm (10.39 in / 5 days,
  2 dead, 200+ rescued) — stories the top 3 all missed. v2 lost with
  duel +1 only (10 pictured, Trump-led agenda heroes) — the bar is +2.
- news-image-20261203 v4 study (`news-image-20261203-v4-study.md`):
  the 3 Dec top 1–3 were NEW entries accepted 06:40–08:05 UTC with a new
  formula (31–32 stories, 12 regions, 13–14 drawn scenes); small number
  chips on EVERY panel (top-right corner, never covering the subject);
  WHY IT MATTERS back on heroes; a "TONIGHT STILL TO COME" box for
  not-yet-happened items; DATE CHECK honesty moved to a one-line footer
  strip in the winners ("EARLIER NEWS, NOT SHOWN AS DEC 3: …").
- news-image-20261203 v10 duel (`news-image-20261203-v10-duel.md`,
  4 Dec ~09:25 WIB): the live leaderboard is VOLATILE — the #1 at 09:00
  fell to #1,294 by 09:25; a local duel win is NOT proof of a live rank
  (v4 passed its duel with margin 2/3/2, then fell to #2,954 live).
  Duel is a gate, not a guarantee. Juri live: z-ai/glm-5.3-flash,
  pairwise, criteria in order: (1) one day + date name; (2) selection /
  breadth; (3) legibility; (4) faithfulness to reporting; (5) craft.

### The winning skeleton (copy the shape, write fresh code + fresh news)

1. Dark-navy masthead band: "THE WORLD IN ONE DAY" in gold small caps +
   huge white serif date "Saturday 5 December 2026".
2. Red subhead strip naming 5–6 top stories.
3. Numbers strip (6 numbers, the day's human numbers first — dead,
   rescued, counts — not dollar totals).
4. 3 large hero scenes, each with WHY IT MATTERS + source +
   OFFICIAL/CONFIRMED/REPORTED/CLAIM/TODAY badge. Heroes must be scenes
   a viewer recognises in one second; consensus top stories of the day,
   in the order the field agrees on.
5. 15 pictured stories (3 rows of 5), small number chip top-right of
   EVERY panel, body ≤88 chars so it fits two lines with no truncation.
6. Pin map + ALSO list (numbered, 2 columns, one line per story).
7. Region-count bar computed from the story list (aim 12 regions;
   count loosely: Caribbean, South America, Global, Space count).
8. UTC timeline strip (verified times + scheduled times, labelled).
9. DATE CHECK honesty strip: what is agenda vs outcome, what was left
   out and why, and the traps caught (see §3).
10. HOW SURE legend: OFFICIAL / CONFIRMED / REPORTED / CLAIM / TODAY.

### Candidates to consider at build time (and why most lose)

1. Numbers-led cover — rejected: judge reads scenes first; a stat wall
   looks like a dashboard (25 Nov post-mortem; r3/r4 "301" box read as
   unfinished).
2. Three chart heroes — rejected: charts are the weakest hero form in
   every winning round (one bar-chart hero won once; do not bet on it).
3. Map-led cover — rejected: winners use the map as support, never hero.
4. One-country / one-man cover — rejected: breadth across regions/fields
   is criterion 2.
5. Copy the live #1 story-for-story — rejected: no edge, and a tie loses
   to the incumbent.
6. Chosen: classic broadsheet on the winners' skeleton, beat the leaders
   on content — consensus heroes PLUS the big verified stories the top 3
   miss.

## 1. The news: what was verified, what was caught, what was left out

[BUILDER FILLS THIS AT BUILD TIME, 5 Dec only. Every story: fact +
source (primary first) + HOW SURE badge + time in UTC. Agenda items
(scheduled, no outcome yet) must be labelled TODAY/expected, never
presented as results.]

### Verified stories (all happened or first reported Sat 5 Dec 2026, UTC day)

Heroes:
- **(1) Kyiv/Kaniv barrage — CONFIRMED (Reuters, 5 Dec 09:59 UTC).** 4 killed (Kyiv + Kharkiv region); Russia launched 25 cruise missiles (all shot down) + 123 long-range drones (most neutralised) + ballistic missiles that hit Kyiv and Kaniv; Kaniv hydroelectric dam targeted, its road closed to traffic. Attack began 18:30 Dec 4, ran overnight into Sat morning.
- **(2) Gambia votes — TODAY (Reuters, AP, 5 Dec).** Polls 08:00–17:00 GMT; 1,146,474 registered voters, 1,773 stations, 7 candidates; Barrow (NPP) seeks a third term; Nov survey: Barrow 37.9%, Darboe 24.2%; results expected Sunday. First vote since parliament rejected a two-term limit (2024). Marble-in-drum voting.
- **(3) Reko Diq siege — CONFIRMED (AP, 5 Dec).** Gunmen attacked the Barrick copper-gold camp in Balochistan before dawn Sat; 5 killed (4 civilians + 1 security), 14 wounded, ~24–30 hostages incl. 2 Australians + 2 South Africans; 950+ rescued; BLF claimed responsibility; PM Sharif: hostage recovery is top priority.

Pictured (4–18):
- **(4) Bitcoin — CONFIRMED (CoinMetrics/CoinGecko via CoinDesk/CryptoTimes, 5 Dec 02:06 UTC).** Flash-crashed to $43,671 early Saturday, worst week since Nov 2022; fell below $50,000 Friday on NSA/AI-encryption fears; $3.79B liquidations in 24h.
- **(5) Fujairah tanker — CONFIRMED (UKMTO/Reuters, 5 Dec 04:56 UTC).** Unknown projectile struck tanker 18 nm east of Fujairah (Indian-flagged MT Desh Viraat, ToI); fire extinguished, all 33 crew safe.
- **(6) MI6 600,000+ — OFFICIAL (CNN/AP, Doha Forum, 5 Dec ~14:45 UTC).** MI6 chief Blaise Metreweli: 600,000+ Russian troops killed, 1.6M+ total casualties, ~50,000/month; war now longer than WWI; AI "cognitive warfare" warning.
- **(7) Fort Hood firing squad — TODAY (AP, 5 Dec).** US Army set to execute ex-Maj. Nidal Hasan at 19:00 UTC (1 p.m. CST); first US military execution since 1961; Supreme Court denied a final stay.
- **(8) SpiceJet — OFFICIAL (PTI/Reuters, 5 Dec).** Suspends all scheduled flights 5–10 Dec (announced Fri evening), resumes 11 Dec; charters continue; ~6 aircraft operational; DGCA cut winter schedule 66→20/day.
- **(9) Gaza floods — CONFIRMED (Anadolu/WHO, 5 Dec).** 12 displacement camps flooded, 4,000+ people hit (Govt Media Office statement Sat); WHO: 570 meningitis cases since mid-Oct, 4× last year.
- **(10) Nigeria Plateau — REPORTED (Reuters, 5 Dec).** 30+ killed, 1,000+ houses burnt in Barkin Ladi raids (Thu night–Fri); BYM later updated toll to 62 on Sat.
- **(11) Ukraine power cuts — OFFICIAL (Ukrenergo/IAEA, 5 Dec).** Round-the-clock hourly outages in most regions Sat; IAEA-brokered local ceasefire in effect Sat lets crews repair the ZNPP 330 kV line (28th blackout since 25 Nov).
- **(12) Machado & González — CONFIRMED (El País, Al Jazeera, La Patilla; also in live #1/#2/#3).** Exiled leaders rally together at Coromoto (Guanare) for Venezuela elections.
- **(13) Bolivia strike — REPORTED (Infobae, ANF, Reuters; live #1/#2).** Diesel-subsidy strike day 6; transport unions keep highway blockades in Santa Cruz and Potosí after talks with President Paz's government broke down.
- **(14) Meloni at Atreju — TODAY (ANSA, Guardian; live #1/#2).** Italian PM gives keynote at Rome's Atreju rally, Circus Maximus, 18:00 CET.
- **(33) KZN gales — REPORTED (SAWS, SABC, Citizen; live #1).** Severe Saturday storms fell trees, ripped roofs, collapsed walls along the KwaZulu-Natal coast. (Moved to ALSO in v3.)
- **(16) F1 Abu Dhabi qualifying — TODAY (F1; live #1/#2 timelines 14:00).** Title decider qualifying; Norris fastest in final practice (live #3 ALSO).
- **(17) SpaceX NROL-132 — TODAY (SpaceX/VC Star, 5 Dec).** Falcon 9 due 19:48 UTC from Vandenberg SLC-4E; booster B1088 on its 21st flight; NRO reconnaissance satellites.
- **(15) Riyadh missile downed — CONFIRMED (Reuters, 5 Dec, early Saturday).** Saudi-led coalition intercepted and destroyed a Houthi ballistic missile toward the Riyadh region early Saturday, plus a drone the same morning; civil-defence alert, then all-clear; third night in a row of Houthi fire on the capital. Live #2 has it as hero 2; live #1 and #3 miss it.
- **(18) Wamena Hercules airlift — CONFIRMED (Antara Foto 5 Dec 16:10 WIB; jawawa.id).** TNI deployed 3 Hercules aircraft to evacuate residents affected by the unrest in Wamena to Jayapura, Biak, South Sulawesi and Java; up to 6 sorties, 100–120 passengers per flight, free. Live #3 has it in its ALSO list; live #1 and #2 miss it. (Evacuation flights also ran Thu 3 Dec — the 3-plane deployment and Saturday boardings are the 5 Dec development.)
- **(34) UEFA WWC deciders — TODAY (UEFA, FIFA; live #1/#2/#3).** 16 sides play 2027 Women's World Cup qualifying round-2 second legs, incl. Ukraine–England. (Moved to ALSO in v3 to make room for the Riyadh and Wamena pictured stories.)

ALSO (19–32): corroborated by the live top-3 entries' own sourcing (named outlets on their pages) and, where noted, primary reporting: Waltz named White House press secretary (04:30 UTC, live #3 timeline); Zaporizhzhia IAEA repairs (live #3 ALSO; IAEA ceasefire verified above); Farasan pier hit (live #1/#2/#3); Aramco January crude prices (live #3); Taipei defence budget (live #3); Wadephul Pakistan-China trip (live #3); Iran mine claims — CLAIM (Reuters could not verify; Rapid Read 5 Dec); Canary 365 migrants (live #3); Sudan RSF Blue Nile (live #3); Karachi rain 2 killed (live #3); Pacific M6.1 (live #3 timeline 05:49); Kashmir snow (live #3); Carney Charlemagne Prize (live #3); Geneva chess rest day, Sindarov 5.5–3.5 (live #3; FIDE).

### Traps caught during research (stories that LOOK like 5 Dec news but are not)

- **F-16 Hormuz crash — 4 Dec, LEFT OUT.** The crash happened Friday 4 Dec (CENTCOM confirmed the rescue Sat 5 Dec). All three live top entries list it in their DATE CHECK as NOT 5 Dec. v1 of this entry had it as hero 1 — REWORKED OUT in v2.
- **US jobs −6,000 / Bolton jailed / Fujian tunnel fire 26 / Papua toll 64 — all 4 Dec, LEFT OUT.** All four were Friday events in the 5 Dec morning papers; the live top 3 exclude all of them. v1 had them as hero 2 + pictured — REWORKED OUT in v2.
- **Sarov blast, 5 killed — 3 Dec evening, LEFT OUT** (reported Fri 4 Dec).
- **Sydney 40°C heat — peaked Fri 4 Dec, LEFT OUT.** Observatory Hill hit 40°C at 15:00 Fri; cooler conditions arrived Sat. Live #1 shows it as a Dec 5 story — a date error this entry does not repeat.
- **Sri Lanka "355" — NEVER USED.** DMC figure from 1 Dec 2025; Cyclone Ditwah landed 28 Nov 2025.
- **El Niño "strongest since 1950" — reported 3 Dec, LEFT OUT.**
- **Türkiye quake M5.5 Çorum (3 Dec), Epstein file vote (2 Dec) — LEFT OUT.**
- **SpaceX NROL-132 and the Fort Hood execution are SCHEDULED (19:48 / 19:00 UTC), not results** — labelled TODAY on the page, and the DATE CHECK says so.
- **Bitcoin $41,500 vs $43,671:** the page uses the verified early-Saturday low $43,671 (02:06 UTC, CoinGecko); the later ~$41,500 low (13:03 UTC) appears in live #3 but was not independently fetched — not used.

## 2. Date-check rules (hard)

- News window: Saturday 5 December 2026 (UTC day). Stories from 3–4 Dec
  may appear ONLY as "reported on 5 Dec" items with the DATE CHECK
  saying so honestly — the same "reported-on-the-day" precedent as the
  4 Dec entry's El Niño item and the California storm item.
- NEVER invent an outcome for an agenda item (election, rate decision,
  court ruling, match): state the expectation + the time it is due.
- NEVER use the Sri Lanka 355 figure. It was the DMC's 1 Dec 2025
  figure; Cyclone Ditwah made landfall 28 Nov 2025. Verified
  replacement for storm tolls: California storm — Thousand Oaks
  10.39 in over five days (10.14 in in 48 h), 2 dead/presumed dead in
  Ventura County, 200+ rescues (NWS / Ventura County).
- Every number on the page must trace to a named primary source on the
  page. No number from memory.

## 3. How the image was made

`draw.py` (this repo, written by hand in the build session) draws every
panel with PIL and the DejaVu fonts — no photographs, no copied image,
no network, no clock. `main.ts` copies the committed `entry.png` to the
output directory and verifies the copy landed whole. Two runs of
`main.ts` produce byte-identical output. Renders are reviewed visually
(full size + 300px downscale for legibility) before the duel.

### v2 → v3 rework (5 Dec ~19:00 UTC, after the first duel: +1 / +1 / −1)

The duel bar (+2 in both directions vs ≥2 of the top 3) was NOT met: vs #1
and #2 the entry won breadth + faithfulness but lost craft (their drawn
art is richer) and slightly legibility (their pictured cells are bigger);
vs #3 (37 stories, best art) it lost narrowly. v3 answers with (a) two
new pictured stories the top 3 mostly miss — the Riyadh missile downing
(#1 and #3 miss it) and the Wamena Hercules airlift (#1 and #2 miss it),
verified above, replacing KZN gales and the WWC deciders (both moved to
ALSO, so the story count rises 32 → 34); and (b) richer drawn scenes
everywhere — grid lines, lit windows, flags, crowds, grandstands, runway
lights, in-scene tags moved off the number-chip corner. No layout change.

### v1 → v2 rework (5 Dec ~17:45 UTC, after reading the live top 3)

v1 (md5 db86c75f…, then a9cdb80a…) had the F-16 crash as hero 1 and the
Fujian tunnel fire as hero 2, plus US jobs, Bolton, Papua and Sarov as
pictured — all 4 Dec events, presented with a "reported on 5 Dec"
disclaimer. Reading the live top 3 showed all three explicitly list
those exact events in their DATE CHECK as NOT 5 Dec, and the field's
date discipline is strict same-day-only. v2 (this commit) rebuilds the
story list from scratch: Kyiv barrage + Gambia + Reko Diq heroes;
Bitcoin, Fujairah, MI6, Fort Hood, SpiceJet, Gaza floods, Nigeria,
Ukraine power cuts, Machado/González, Bolivia, Meloni, KZN, F1, SpaceX,
WWC pictured; 14 fresh ALSO items. Every v2 story happened or was
first reported on Sat 5 Dec 2026, and the DATE CHECK now names the
excluded 4 Dec items instead of smuggling them in. Layout code is the
same skeleton; all 18 scene drawings were redrawn/written for the new
stories (dam, ballot, plane, flood, village, power, march, strike,
podium, storm, racecar, rocket, football).

## 4. Duel result

Field 8,377 entries (leaderboard refreshed 5 Dec 2026 ~19:10 UTC); top 3
all 12-0-0. **v3: +2 / +2 vs #1 voryxis, +2 / +2 vs #2
erintipiter-pixel, −1 / −1 vs #3 icantcodefyi.** Bar (+2 both directions
vs ≥2 of the top 3) MET — v2 was +1 / +1 / −1 and failed the bar; v3
fixed it with the Riyadh + Wamena pictured stories (34 stories) and
richer scenes. Full per-rubric reasoning in [DUEL.md](DUEL.md).
Caveat: the local jury is not the live jury; a local duel win is a gate,
not proof of a live rank.

**v5 (6 Dec 2026 ~20:00 WIB, new live top 3 — jakadul / steady-quasar /
golden-owl): +1 / +1 vs #1, +2 / +2 vs #2, +1 / +1 vs #3.** Both
directions identical. v5 wins every direction, but the strict bar (+2
vs ≥2 of the top 3) is NOT met — only #2 is +2. #1's breadth uniques
are tied with v5's (~12 each) and its remaining uniques are a
double-count risk, claims, or 4 Dec items; #3's craft edge is clear
and faithfulness is a tie. Two rework rounds were done (5 ALSO swaps +
craft, then Mangione); a third would trade uniques 1-for-1. The
Force_Last call is the coordinator's — see [STUDY-v5.md](STUDY-v5.md)
§5 and [DUEL.md](DUEL.md).
