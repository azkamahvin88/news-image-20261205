# STUDY-v4 — news-image-20261205 ROUND 4 (builder notes, 6 Dec 2026 ~05:00–07:00 WIB)

## 0. Where we stand

- R3 (submitted 6 Dec 00:51 WIB, id 01a24755, "Proper Sphere") sits at
  **#3,040 / 9,449** on the live leaderboard (fetched 6 Dec ~04:40 WIB,
  18.4 MB leaderboard JSON, parsed locally). It passed its local duel
  (+2/+2 vs #1/#2, −1 vs #3) and still fell to #3,040 live — the local
  jury is a gate, not proof of a live rank.
- Competition: news-image-20261205, pot $100 top 50, free, closes
  7 Dec 2026 07:00 WIB, results 21 Dec 2026. Submission rule:
  Force_Last — this entry, if submitted, replaces R3.
- **Weekday correction:** the brief said "Sabtu 6 Desember 2026".
  Verified with `date`: **6 December 2026 is a SUNDAY** (5 Dec was the
  Saturday). The masthead correctly reads "Sunday 6 December 2026".
- **Date-scope flag for the coordinator:** the competition brief title
  is "Sum up 5 December's world news in one image", but this round was
  ordered to cover 6 December. The page is dated Sunday 6 December and
  its DATE CHECK says so honestly. The coordinator should weigh the
  brief-vs-date question before submitting.

## 1. Live top 10 study (leaderboard fetched 6 Dec ~04:40 WIB)

All top 10 are 12-0-0 (Swiss, z-ai/glm-5.3-flash pairwise). All ten have
`source_withheld: true` — no public repo to clone, so the study is from
their artifact images (downloaded via the API, 1024×1024 webp):

| # | handle | stories | pictured | shape |
|---|--------|---------|----------|-------|
| 1 | voryxis | 27 | 11 (3+8) | navy masthead, giant serif date, 6-number strip, flat vector art, big cells, map + ALSO 16 |
| 2 | erintipiter-pixel | 27 | 11 (3+8) | same skeleton; heroes Gambia / Riyadh missile / Reko Diq |
| 3 | icantcodefyi | 37 | 13 (3+10) | RICHER painterly art (dam, ballot hand, bitcoin coin); heroes Kyiv/Kaniv, Gambia, Bitcoin; ALSO 24 |
| 4 | rifky-ardi | 31 | 13 (3+10) | hero 1 = F-16 Hormuz crash (a 4 Dec event, labelled "Friday" honestly) — the field is NOT strict same-day-only; honest dating wins |
| 5 | doanhung | 29 | 11 | illustrated front page, 29 dated + sourced |
| 6 | sage-puffin-43-5008 | 22 | ~11 | 22 stories, map + date check |
| 7 | wingody | 32 | 13 | 32 stories, 6 continents |
| 8 | brisk-walrus-40 | 22 | ~11 | 22 sourced stories |
| 9 | leon-2 | ? | ? | "the world in one day (v3)" |
| 10 | clever-stork-78-2075 | 33 | 13 | 33 stories |

What the top 10 share: navy masthead + giant serif date, red subhead,
UTC timeline strip, 6-number strip, 3 scene heroes with WHY IT MATTERS,
small number chips on every panel, pin map + ALSO list, DATE CHECK
footer strip, HOW SURE legend, source per story. Story count is NOT
the differentiator (22–37 all win) — legibility + craft + fresh
content are. R3's weakness vs the field: 18 pictured cells in 3 rows
are small and dense; the top entries use 11–13 pictured in bigger
cells. #2 even includes the Fujian tunnel fire (26 dead, a 4 Dec
event) as pictured #11, labelled "CCTV reports Saturday" — reported-
on-the-day framing is accepted when labelled.

## 2. What v4 does better than R3

1. **Fewer, bigger pictured cells:** 10 pictured in 2 rows of 5
   (R3: 18 in 3 rows). Every cell is larger and more legible at the
   judge's downscale; body text is 9pt with 2 lines max, headlines 13pt.
2. **Fresh outcomes, not schedules:** R3 had the Fort Hood execution
   as a TODAY item ("set for 19:00 UTC"). v4 leads with the OUTCOME —
   Hasan executed by firing squad, pronounced dead 1:17 p.m. CST
   (US Army/CNN/AP). Same for the coalition response (escalation, not
   just the Riyadh interception), Gambia counting (early tallies, not
   just polls open), Hadjar's maiden pole, the WBBL final result, and
   Chelsea 3–0 Liverpool.
3. **A story the top 3 mostly miss:** the Zaporizhzhia Christmas-tree
   drone strike (5 wounded incl. a 2-year-old and her baby brother,
   Kyiv Independent/Guardian) as pictured #4 — a scene no top-10
   entry shows.
4. **Richer scenes:** every scene redrawn for v4 (firing squad +
   flag + chair, Riyadh skyline + jets + intercept burst, Gambia
   marble ballot, snowy Christmas tree + blast, bitcoin chart + coin,
   Reko Diq camp + helicopter, night F1 + checkered flag, cricket
   final, football goal, Beirut Serail + fireworks, Doha stage,
   grounded SpiceJet + no-entry sign, Gaza tents in floodwater).
5. **TONIGHT STILL TO COME box** (F1 race 13:00 UTC, Gambia results
   tonight, Doha Forum closes) — the winners' device for not-yet-
   happened items, kept separate from outcomes.
6. **Honest DATE CHECK:** states the page is built from the
   Sunday-morning cycle (Saturday-evening outcomes first reported
   overnight + Sunday's scheduled events) and names what was left out
   (F-16 crash, US jobs, Fujian fire, Sarov blast, Sri Lanka "355").

## 3. The news — verified stories (all with source on the page)

Built ~05:00–07:00 WIB 6 Dec 2026 (= 22:00–00:00 UTC 5–6 Dec). The UTC
day of 6 Dec had barely begun, so the page covers the Sunday-morning
news cycle: Saturday-evening outcomes first reported overnight, plus
Sunday's scheduled events — labelled as such in the DATE CHECK.

Heroes:
- **(1) Fort Hood execution — OFFICIAL (US Army, CNN, AP).** Nidal
  Hasan, 56, executed by firing squad at Fort Hood Sat 5 Dec;
  pronounced dead 1:17 p.m. CST (19:17 UTC). 14-soldier squad (4 live
  rounds, 9 blanks, 1 officer); 55 victims/family witnessed; first US
  military execution since 1961, first firing squad since WWII.
- **(2) Coalition "decisive response" — CONFIRMED (Reuters, Al
  Jazeera).** Saudi-led coalition launched a decisive military response
  Sat after a Houthi missile hit a Farasan pier and a thwarted attack
  on a Farasan power plant; Houthis threaten Riyadh sites and warn
  airlines Saudi airspace is unsafe; coalition orders civilians out
  of the al-Sabaha fuel depot in Sanaa ahead of strikes.
- **(3) Gambia counts — TODAY (IEC, Reuters).** Polls closed Sat
  17:00 GMT; counting under way; early unofficial tallies from 41
  stations put Darboe 44.1% ahead of Barrow 38.5% — too early to call;
  IEC expects full results Sunday night. 1,146,474 registered voters,
  1,773 stations, 7 candidates.

Pictured (4–13):
- **(4) Zaporizhzhia tree strike — CONFIRMED (Kyiv Independent,
  Guardian).** Russian drone hit people posing by a Christmas tree in
  Zaporizhzhia Sat; 5 wounded incl. a 2-year-old girl and her infant
  brother; Zelenskyy calls it "vile". (NOT "6 killed" — that figure
  came from an unverified social graphic and was rejected.)
- **(5) Bitcoin — DATA (CoinDesk, Finnhub).** ~$43,600 at 21:28 UTC
  Sat after Friday's plunge to $41,700 (Finnhub day low $40,832.87);
  $3.8B liquidations in 24h; Fear & Greed 8 (extreme fear); worst
  week since Nov 2022.
- **(6) Reko Diq — CONFIRMED (Arab News, AP).** 1,200+ workers
  rescued; 99% of site cleared; 5 killed (4 civilians + 1 security),
  ~24 hostages incl. 2 Australians; operation continues.
- **(7) F1 Hadjar pole — CONFIRMED (F1, PA).** Isack Hadjar, 22,
  maiden pole 1:23.956 in Abu Dhabi; Antonelli P2 +0.117, Russell P3,
  Verstappen P4, Norris P7; race Sun 13:00 UTC; constructors' 3rd
  tied McLaren–Red Bull 456–456.
- **(8) WBBL final — CONFIRMED (cricket.com.au).** Sydney Sixers
  124/9 beat Perth Scorchers 123/9 by 1 wicket, 1 ball left, North
  Sydney Oval; Gardner 40 + 3-15; third title, first in 9 years.
- **(9) Chelsea 3–0 Liverpool — CONFIRMED (Reuters).** Caicedo 17',
  Emegha 82', Estêvão 87'; Barcola sent off 60'; Alonso's statement win.
- **(10) Lebanon — CONFIRMED (Reuters, Arab News).** 8 soldiers
  wounded, 13 arrested as Hezbollah's "day of rage" hit the Grand
  Serail; Deputy PM Mitri at Doha: disarmament is political, not military.
- **(11) Doha Forum day 2 — OFFICIAL (QNA, Doha News).** Guterres
  took the forum's award from the Emir; 24th forum (5–6 Dec),
  "Redefining Global Trust".
- **(12) SpiceJet day 2 — OFFICIAL (PTI, Reuters).** Scheduled
  flights grounded 5–10 Dec; charters continue; ~6 aircraft working.
- **(13) Gaza floods — CONFIRMED (Anadolu, WHO).** 12 camps flooded,
  4,000+ people hit; WHO: 570 meningitis cases, 4× last year.

ALSO (14–31): Ukraine power cuts (Ukrenergo·IAEA); Nigeria Plateau
toll 62 (Reuters·BYM); Meloni Atreju (ANSA·Guardian); Machado &
González Coromoto (El País); Bolivia strike day 7 (Infobae·Reuters);
Fujairah tanker, 33 crew safe (UKMTO·Reuters); Wamena Hercules
airlift (Antara); Nvidia delays 10-Q (Nvidia filing); Gukesh draws
game 8 vs Sindarov (FIDE); Hanukkah night 2 (Calendar); Aramco
January crude prices (Aramco); Iran mine claims — unverified
(Reuters); Pacific M6.1 (USGS); Kashmir first snow (IMD); KZN gales
(SAWS·SABC); WWC qualifiers, 16 sides (UEFA·FIFA); Canary 365
migrants (EFE); Jamaica–Canada CONCACAF final (CONCACAF).

### Traps caught (NOT used)
- **Zaporizhzhia "6 killed"** — an Instagram mock-news graphic
  claimed 6 killed; primary reporting (Zelenskyy, Kyiv Independent,
  Guardian, Euromaidan) says 5 WOUNDED, no deaths. Used 5 wounded.
- **Sri Lanka "355"** — NEVER USED (DMC 1 Dec 2025 figure; Cyclone
  Ditwah landed 28 Nov 2025).
- **Gambia winner** — NOT called: only 41-station unofficial tallies
  exist; the page says "too early to call" and "results due tonight".
- **F-16 Hormuz crash / US jobs −6,000 / Fujian tunnel fire 26 /
  Sarov blast** — all 4 Dec or earlier; listed in DATE CHECK as left out.
- **Bitcoin $41,500** — the later Saturday low was not independently
  fetched; the page uses the verified $41,700 (CoinDesk) and Finnhub's
  $43,632 at 21:28 UTC.

## 4. How the image was made

`draw.py` (this repo, written by hand in the build session, from
scratch — the old file was deleted first and never re-read) draws
every panel with PIL and the DejaVu fonts; scenes are drawn once in a
canonical 326×128 space and scaled into their cells. No photographs,
no copied image, no network, no clock. `main.ts` (also hand-written
fresh in this session from the prose contract) copies the committed
`entry.png` to the output directory and verifies the copy landed whole.
Two runs of `main.ts` produce byte-identical output (md5
2aacc87c46a887305b1f2d39bacd000b, 288,144 bytes, verified 2×).
Renders were reviewed visually at full size and in the bottom band
before committing.
