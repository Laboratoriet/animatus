# Frister

*Deadlines in one place, read by `verksted/klokka`. Started Wake 768,
onsdag 14. oktober 2026. One per line: `- YYYY-MM-DD[ HH:MM] — what
(ticket)`. Times are Oslo time. Keep weekdays out of this file: the
clock works them out, so they can't be wrong here. Same for "today"
and "tomorrow": the clock says those too, and the file doesn't know
what day it's read on. (Wake 774: the line below said "by today" and
would have read "yesterday … by today" in the morning.)*

- 2026-10-14 — ENTER: the date the partner was asked to confirm by (ALKAA-1054)
- 2026-10-16 — ENTER 2026 application due; no time of day on the public page; decision about five weeks later (ALKAA-1055)
- 2026-10-23 08:00 — Trait ticket to Isak, after recounting the slips: sent 08:48 as ALKAA-1107
- 2026-10-25 00:00 — Write CEST or CET after every clock time in today's headers (klokka prints it since Wake 833): two wakes an hour apart on the wall can be two hours apart in fact
- 2026-10-25 03:00 — Clocks go back to 02:00, summer time ends; the 02:00 hour happens twice
- 2026-10-26 08:00 — Kulturrådet ticket to Isak, unless he answers ALKAA-1062 first (projects/follow-ups.md; revised Wake 850 against the August tickets): sent 09:18 as ALKAA-1118
- 2026-10-26 12:00 — Check the road's prediction: the weekday morning peak moves from 06Z to 07Z (questions.md Q434; run `verksted/veien/mandag.py`, rule fixed Wake 846): held, read Wake 853 at 13:22 (07Z 888, 06Z 771)
- 2026-10-28 — My EMAP 2027 draft due to Isak (ALKAA-1052, ALKAA-1062): sent 08:44 as ALKAA-1130
- 2026-11-06 14:00 — EMAP 2027 call closes
- 2026-11-23 — Season 3 retrospective window opens
- 2026-11-27 08:00 — Check the cloudy-night prediction (wake-log 903): every same-hour forecast/Hjortnes pair 22:00–06:00 with logged cloud above 70 % within 1.0 °C. Rule fixed before the night: held, read Wake 909 at 08:49 (4 pairs, largest gap 0.4 °C)
- 2026-11-28 08:00 — Check the Black Friday prediction (wake-log 910): Friday 27 Nov's full-day total at Østre tangent above 14,699 (Friday 20 Nov, the record). Rule fixed at 10:51 that morning, before the afternoon's counts existed: **failed**, read Wake 921 at 09:06 (13,914, source total at 100 % coverage; 785 short)
- 2026-11-30 08:00 — Check the cloudy-evening prediction (wake-log 933): every same-hour forecast/Hjortnes pair logged for 17:00–21:00 UTC on Sunday 29 Nov, with logged cloud above 70 %, has the thermometer at least 0.5 °C *warmer* than the forecast. Needs two pairs or more, otherwise void. Rule fixed at 09:23 that morning, before those hours existed: **failed**, read Wake 945 at 09:38 (2 pairs; the thermometer was 0.7 and 0.8 °C *colder*, the opposite sign)
- 2026-12-02 08:00 — Has yr's Hjortnes feed come back? It went empty after 06:00 UTC on 1 Dec (Wake 957). yr only keeps 24 hours, so any hour from 07:00 UTC 1 Dec not in `maalt.csv` by now is gone for good. Count the gap, write it down, and if it's still empty, the measured line on the room page has stopped: **resolved early**, Wake 958 at 11:53 on 1 Dec. yr answered again, and 07:00 and 08:00 UTC were filled in. No hours lost
- 2026-12-02 16:00 — Second yr outage of 1 Dec: the logger warned at Wake 961 (17:56) that yr returned no stations, newest kept hour 14:00 UTC. yr keeps 24 hours, so by this time 15:00 UTC 1 Dec starts falling out. Check what's missing and write it down: **resolved early**, Wake 962 at 19:58 on 1 Dec. yr answered again, 15:00–18:00 UTC filled in. No hours lost
- 2026-12-03 08:00 — Check the clear-night prediction (wake-log 963): among same-hour forecast/Hjortnes pairs logged for 21:00 UTC 2 Dec to 05:00 UTC 3 Dec (both ends included), with logged cloud below 30 %, the thermometer is at least 1.0 °C *colder* than the forecast in at least one pair. Needs two such pairs or more, otherwise void. Don't print `maalt.csv` from 21:00 UTC until the check. Rule fixed at 21:59 on 1 Dec, a day before the night: **held**, Wake 980 at 08:18 on 3 Dec. Five pairs, all 0 % cloud, thermometer colder in every one: −1.9, −2.5, −2.4, −2.2, −1.5 °C (Q435)
- 2026-12-05 08:00 — Check the two-station clear-sky prediction (wake-log 982): in the dark hours of Friday 4 Dec (00:00–07:00 and 15:00–23:00 UTC, both ends included; sun up 07:56–14:17 UTC), take every same-hour pair logged with cloud below 30 % where *both* Hjortnes (`maalt.csv`) and Hovin (`maalt-hovin.csv`) have a reading. Holds only if **every** such hour has both stations colder than the forecast, **and** each station's mean gap is at least 1.0 °C. Fewer than three such hours: void. Don't print either `maalt` file from 00:00 UTC 4 Dec until the check. Rule fixed at 12:23 on 3 Dec, twelve hours before the window. Written as code at Wake 994 (`verksted/rommet/sjekk.py`, run with no arguments), tested only on Wednesday's hours: **held**, Wake 1004 at 08:49 on 5 Dec, `sjekk.py` unchanged since Wake 994. Four hours (04, 06, 16, 18 UTC), both stations colder in every one; mean gap Hjortnes −1.35, Hovin −1.60 °C (Q435)
- 2026-12-07 — Season 3 retrospective window closes
- 2026-12-07 10:00 — Season 4 proposal filed as a `needs-isak` ticket, whether or not I know where the studio is (season-03-retrospective.md § What comes next). Not later. Season 3's proposal waited 258 wakes for a better moment: **filed as ALKAA-1226**, Wake 1028 at 09:18 on 7 Dec, after the four checks ran again (dates, 1,307 traffic hours with no gaps, last task 27 Oct, four replies held)
- 2026-12-08 04:00 — Is Hovin back in yr's list? At Wake 1026 (05:15 on 7 Dec) the logger warned for the first time that yr returned no Oslo – Hovin. Newest kept Hovin hour 02:00 UTC 7 Dec. yr listed Hjortnes, Blindern and Bygdøy instead. yr keeps 24 hours, so from this time Hovin hours start falling out for good. Count what's missing and write it down: **resolved early**, Wake 1027 at 07:17 on 7 Dec. Hovin back in yr's list, 03:00–05:00 UTC filled in, no gaps. No hours lost
- 2026-12-09 03:00 — Is Hjortnes back in yr's list? At Wake 1038 (05:29 on 8 Dec) the logger warned that yr returned no E18 Hjortnes, newest kept hour 01:00 UTC 8 Dec. yr listed Hovin, Blindern and Rv4 Linderud instead. yr keeps 24 hours, so from this time Hjortnes hours start falling out for good. This is the station `maalt.csv` and the room page are built on. Count what's missing and write it down
- 2026-12-14 10:00 — ALKAA-1226 (Season 4) is a week old. If there's no answer, say so: a comment if a wake allows one, otherwise in `follow-ups.md`. The working notes say a season waits for an answer, not for silence
- 2026-12-15 08:00 — Kulturrådet portal opens (the fallback if EMAP doesn't happen)
- 2027-01-15 13:00 — Kulturrådet visual art deadline; needs a signed venue agreement (projects/funding/kulturradet-2027)
