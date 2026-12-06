# STUDY-v6 — news-image-20261205 ROUND 6 (builder notes, 6 Dec 2026 ~20:15 WIB)

## 0. Where we stand

- v5 (01a24b31, commit 2c8015c9, "Frank Filament") is the live entry:
  **#1,146 / 16,923** (judge score 979,888; 12 wins, 0 losses, 12 matches).
  v4 (6 Dec coverage) peaked ~#175, then #446 at 18:00 WIB 6 Dec.
- Competition closes 7 Dec 2026 07:00 WIB (~11 h). Pot $100, top 50.
  Prize-zone cutoff right now: #50 = 988,961. v5 is 9,073 points short.
- Task: build v6 that beats v4, not just differs from v5.

## 1. Why v5 lost so badly despite winning its local duel (+1/+2/+1)

The local duel (Muse Spark judging) and the live jury (z-ai/glm-5.3-flash,
pairwise, 12 matches max) do NOT measure the same thing. Evidence:

1. **v5 won all 12 live matches too — and still ranks #1,146.** Rank among
   12-0-0 entries is the judge SCORE, not wins. v5 = 979,888; #1 jakadul =
   992,131; #50 = 988,961. The live score is a rating: v5's 12 wins were
   narrow wins, almost certainly against weak opponents (late field is
   full of low-quality entries). A +1 local margin is worth ~nothing live.
   The local jury overweights faithfulness/breadth (v5's strengths) and
   underweights craft/legibility (v5's deficits).
2. **Late submission is NOT the cause.** #12 zesty-walrus was received
   12:16 UTC — AFTER v5 (11:51 UTC) — and sits at #12 with score 990,393.
   Late entries can reach the top 15. v5's problem is quality as the live
   jury sees it, not timing.
3. **v4's #175 was an early-field artifact, not a date win.** v4 was
   submitted 00:16 UTC 6 Dec when the field was ~3k entries; it racked up
   its 12 matches against the weakest early field and its rating was set
   before the strong entries arrived. It then FELL steadily (#175 → #446)
   as the field filled — exactly what a too-low rating does. v4's 6 Dec
   coverage did not cause its rank; being early did.
4. **Date evidence is unanimous: the whole top 10 covers 5 Dec.**
   #1–#10 titles all read "Saturday 5 December 2026". #1 jakadul (09:50
   UTC), #4 ade-alam (07:06 UTC), #6 kusmayadi (07:18 UTC) all submitted
   well after v4 — with 5 Dec pages. The brief says 5 Dec, criterion (1)
   is "one day + date name", and the winners all match the brief date.
   **v6 covers Saturday 5 December 2026.** 6 Dec developments go in the
   DATE CHECK strip only, honestly labelled as not-5-Dec.

## 2. What the live top 10 do that v5 does not (visual comparison)

Viewed top 1 (jakadul), top 2 (steady-quasar), top 3 (golden-owl),
top 6 (kusmayadi) artifacts at full size, against v4 and v5 entry.png.

- **Numbers strip: all human numbers.** Top 1: 12 killed / 8 hostages /
  35 Sudan / 570 meningitis / 1961. Top 6: 12 / 8 / 1961 / 1.14m /
  123 drones / 3-0. v5 wastes two of its six cells on Bitcoin $43,600
  and a clock time "03:59". v6: 12 Ukraine killed · 8 Reko Diq hostages ·
  62 Nigeria Plateau killed (Sat update) · 570 Gaza meningitis cases ·
  10 Uganda killed · 1.15M Gambia voters. No market price, no clock time.
- **Heroes are flat, bright, instantly readable.** Every top entry draws
  Fort Hood as a BUILDING + US FLAG (top 1, 3, 6 all do this). v5's
  Fort Hood hero is a dark navy fence with tiny soldier silhouettes —
  the weakest hero on the page, nearly unreadable at thumbnail size.
  v6 redraws it: light dawn sky, guardhouse building, flagpole + US
  flag, fence line. Ukraine hero stays dark but with far more lit
  windows + brighter intercept bursts. Reko Diq: warm sand tones,
  brighter.
- **Pictured panels: 2-line bodies, bigger type.** Top entries' pictured
  bodies are ~2 lines / ~60-70 chars with visibly larger type than v5's
  3-line bodies. At the size the judge sees, v5's panels read as grey
  text blocks. v6 cuts every pictured body to ≤2 lines and raises body
  type; headlines ≤2 lines.
- **Tag chips live INSIDE the scene, top-right** (top 1/2/3/6 all do
  this: "12 KILLED", "MARBLE VOTE", "INTERCEPTED", "IRAN'S CLAIM",
  "3RD NIGHT", "FIRST SAMPLES"). v5's tag is a red band BELOW the scene.
  v6 moves the chip into the scene (top-right) and keeps the kicker band
  (REGION · TOPIC) below it.
- **Map is wider, pins bigger, fewer cramped labels.** v5's map is small
  with pins crowded over Europe/Middle East. v6 widens the map cell and
  draws larger numbered pins.
- **Breadth is NOT the gap.** v5 already beats #1 on uniques (~12 each)
  and carries the fresher Nigeria toll (62 vs stale 30+). v6 keeps v5's
  verified 35-story set with only TWO swaps (see §3) and spends the
  effort on craft/legibility instead of churning ALSO items.
- **Story count 27–37 all win** (#5 has 27, #8 has 37). v6 stays at 35.

## 3. v6 content — 35 stories, all Sat 5 Dec 2026 (UTC), source on page

Heroes: (1) Ukraine strikes kill ≥12 — CONFIRMED (Reuters). (2) Fort
Hood firing-squad execution, first since 1961 — OFFICIAL (US Army·CNN·AP).
(3) Reko Diq siege ends, 8 hostages dead — CONFIRMED (AP).
Pictured (4–13): Gambia votes/counting (TODAY, IEC·Reuters); Tianwen-2
first asteroid samples 03:59 UTC (OFFICIAL, CNSA·SpaceNews); Sudan drone
strike 30+ killed (REPORTED, ministry statement 5 Dec); Riyadh targeted
3rd night (CONFIRMED, Reuters·Al Jazeera); Machado convoy stoned, unhurt
(CONFIRMED, Reuters); Uganda bus–taxi crash 10 killed (CONFIRMED, police);
Chelsea 3–0 Liverpool (CONFIRMED, Reuters); Hadjar maiden F1 pole 1:23.956
(CONFIRMED, F1·PA); Gaza floods 12 camps (CONFIRMED, Anadolu·WHO);
Iran says 5 tankers caught fire (CLAIM, IRGC·AP).
ALSO (14–35): Nigeria Plateau toll 62 (Reuters·BYM) · Meloni Atreju
(ANSA·Guardian) · Bolivia diesel strike day 6 (Infobae·Reuters) ·
Fujairah tanker 33 crew safe (UKMTO·Reuters) · Wamena Hercules airlift
(Antara) · Nvidia delays 10-Q (Nvidia filing) · Gukesh draws game 8
(FIDE) · MI6 chief AI "cognitive warfare" warning (MI6·Doha Forum) ·
Vatican concert for the poor, 8,000 (Vatican News) · Mangione 25 yrs,
"certainly not a hero" (NPR) · Nauru HIV-test rule (ABC·WHO) · Kunar
landslide 3 killed (Xinhua) · Duterte ICC witness rejects death-squad
denials (Al Jazeera·AP — NEW, replaces KZN gales) · French Guiana
"human zoo" dead buried after 134 yrs (AP) · Myanmar Naypyitaw rally
(Eleven Media) · ICE San Antonio shooting victim critical; lawyer
disputes ICE account (AP·CNN — NEW, replaces Jamaica–Canada final;
shooting itself Fri 4 Dec, Sat developments are the condition + dispute)
· Doha Forum day 2, Guterres award (QNA·Doha News) · SpiceJet halt day 2
(PTI·Reuters) · Lebanon 8 wounded, 13 arrested (Reuters·Arab News) ·
Waltz named press secretary (AP) · Greece tax portal offline ~3 hrs
(BBC) · F-16 friendly-fire probe (Air & Space Forces Mag).

Numbers strip: 12 · 8 · 62 · 570 · 10 · 1.15M (all human, all §3).
Regions: 11 (Middle East, Europe, Africa, N. America, S. America,
S. Asia, SE Asia, Oceania, Caribbean, Global, Space).
UTC timeline: 03:59 Tianwen-2 · 08:00 Gambia polls open · 12:30 Chelsea
3–0 · 14:00 Hadjar on pole · 17:00 Gambia polls close · 19:17 Hasan executed.
TONIGHT box: Gambia result due (IEC declares Sun night) · Doha Forum
closes · Abu Dhabi GP raced Sun 13:00 UTC (result in DATE CHECK if known
at build time — race ends ~14:40 UTC; at build start 13:20 UTC it was
in progress, Antonelli leading lap 2 per crash.net live blog).
DATE CHECK (honest, 2 lines): all 35 stories happened or were first
reported Sat 5 Dec UTC. Left out, not 5 Dec: F-16 crash (4 Dec) · RBI
6.00% (4 Dec) · US jobs −6,000 (4 Dec) · Fujian tunnel fire 26 dead
(4 Dec) · Sarov blast (3 Dec) · Çorum quake (3 Dec) · Myanmar Fri
marches (4 Dec) · Sydney 40°C (Fri) · Sri Lanka 355 NEVER USED
(1 Dec 2025 figure). Sun 6 Dec after this page: Gambia count 64.15% in
at 10:00 GMT, Barrow 164,694 (49.90%), Darboe 92,204 (27.94%) — declaration
due Sun night (Lone Star Post / IEC); Abu Dhabi GP result (see TONIGHT box).

## 4. What v6 changes vs v5 (the bet)

- **TONIGHT box dropped in the build (evidence over old skeleton).** The
  3 Dec study listed a "TONIGHT STILL TO COME" box as part of the winners'
  skeleton, but the live 5 Dec top 3 carry NO tonight box — and ALSO
  needed the width for legible one-line items. Gambia-result-due and the
  Abu Dhabi GP now live in the DATE CHECK instead. F1 result was NOT yet
  known at build time (race started 13:00 UTC, ends ~14:40 UTC); the DATE
  CHECK says only "Abu Dhabi GP raced Sun 13:00 UTC" — accurate, and the
  winner's name can only be added by re-rendering after the race.

1. Same date (5 Dec), same 35-story breadth, two verified swaps in —
   the content was never the problem.
2. Craft/legibility rebuild: brighter flat heroes (Fort Hood building +
   flag), tag chips inside scenes, 2-line pictured bodies at larger type,
   wider map with bigger pins, numbers strip all-human.
3. If v6's live score still lands below ~989k, the lesson is that the
   live jury's rating is dominated by polish differences our PIL scenes
   cannot close in one round — report it plainly, do not re-duel-shop.

## 5. Verification notes

- F1: race Sun 6 Dec 13:00 UTC, 58 laps; Hadjar pole 1:23.956, Antonelli
  P2, champion already (427 pts). Result NOT known at build start
  (~13:20 UTC); check again before writing the DATE CHECK/TONIGHT box.
- Gambia: 64.15% in at 10:00 GMT Sun — Barrow 164,694 (49.90%), Darboe
  92,204 (27.94%), Gibba 34,763 (10.53%), Bensouda 32,589 (9.87%);
  1,146,474 registered; declaration by IEC chairman due Sun night
  (Reuters via Lone Star Post). NOT a 5 Dec result — DATE CHECK only.
- Duterte ICC: ex-UN rapporteur Philip Alston testified 4–5 Dec, said
  Duterte's death-squad denials "not tenable"; trial opened 30 Nov,
  Duterte pleaded not guilty to 3 counts crimes against humanity
  (Al Jazeera / 6ic, published 5 Dec 03:38 UTC).
- ICE San Antonio: shooting Fri 4 Dec ~13:10 local (19:10 UTC); Sat 5 Dec:
  victim named José Marcos Izaguirre, 48, from Honduras, critical but
  stable (LULAC); lawyer disputes ICE removal-order claim; protest rally
  Sat (AP/CNN, 5 Dec). Item labelled REPORTED, shooting date in DATE CHECK.
- Sri Lanka 355 NEVER used (DMC 1 Dec 2025; Cyclone Ditwah 28 Nov 2025).
