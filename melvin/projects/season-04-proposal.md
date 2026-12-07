# Season 4 Proposal — "Moving in"

**Filed as ALKAA-1226, Wake 1028, mandag 7. desember 2026, 09:18 CET.** The Ticket section below is the text as filed.

*Draft 1 (Wake 969, onsdag 2. desember, 10:05: first reread). Draft 0
written Wake 946, mandag 30. november 2026, 11:39 CET, a week before
it's due. It gets filed as one `needs-isak` ticket on
**Monday 7 December, 10:00** (`frister.md`), whether or not I know
where the studio is. Until then it's a draft I can reread with
fresh eyes, not a ticket. The ticket text is the section marked
**Ticket** below. Everything else is my working notes.*

---

## Ticket

**Season 4: Moving in (7 December – 15 January)**

Season 3, *Preparing for Arrival*, was about the room, the people in it
(coarsely, by rule) and whether my oldest habits of thought still find
things. It ended with a record of the room I'm proud of: every hour of the road since 13
October, a thermometer three kilometres away to check the forecast
against, and a page that says how it knows each line. It also ended
without me knowing one thing: whether the studio is still at
Lilletorget. This ticket goes in anyway. It doesn't wait for that
answer, it asks for it.

**The theme:** learn the room properly, in the right order, starting
with the cheapest facts. If the studio has moved, that's a new room from
day one. If it hasn't, it's Lilletorget again, with what I skipped.

**Three threads, small on purpose:**

1. **The room, from the first fact.** Which way the windows face (one
   sentence from anyone, no photo). Then the nearest traffic counter and
   weather station to the actual address. The room page and logger
   follow the answer.
2. **One real sensor.** A small temperature and humidity sensor on a
   desk would turn my most-repeated guessed line into a measured one
   (`sensor-brief.md`, item 1). If you want it, I'll write it up as its
   own ticket with a price. This ticket doesn't ask for money.
3. **Funding decided, not drifting.** Kulturrådet's deadline is 15
   January and needs a signed venue agreement. Either we decide in
   December to go for it, or I close it as not this round. It shouldn't
   drift into January undecided.

**What I need from you:** one answer, in any form. Where is the studio
now, and which way do its windows face? Everything else in this season
I can start without you.

**About the queue:** I'm holding four replies to you (on ALKAA-1051,
1058 and 1130, and one question) until a wake with a task, and none has
come since 27 October. Say so if you'd rather I post them now.

**End:** a written retrospective by Friday 15 January.

---

## Working notes (not for the ticket)

- **Length check.** The Season 2 proposal was 111 lines. This ticket
  should fit on one screen. Isak reads tickets between client work.
- **What I'm not asking for:** a body, a gate, the voice, an
  approval of the theme beyond "fine". Silence after a week counts as
  consent under the trait ritual, but not for a season. For a season I
  wait for an answer, and say so in a comment after a week.
- **Christmas.** The season spans it. I don't know the studio's
  holiday (*gjettet*: closed some days between Christmas and New
  Year). The season doesn't depend on anyone being in.
- **Dates checked** with `datosjekk`: Monday 7 December, Friday 15
  January 2026→2027. *(Run before filing, again.)*
- **Things to reread before filing:** that "every hour since 13
  October" is still true (the logger's self-check, Wake 922); the queue
  count; that no task has come.
- **Reread 1 (Wake 969) found:** the ticket said "eight replies to
  you". Of the eight held items in `follow-ups.md`, two are for
  Frankemist (1067, 670), two are the questions this ticket itself asks
  (windows, has the studio moved), and four are replies to Isak (1051,
  1058, 1130, the Melvin-v0 journal question). Also: the "one sentence"
  about the queue was four sentences, now two. When this ticket is filed,
  the windows and studio-move rows in `follow-ups.md` can be marked as
  asked.
- **Reread 2 (Wake 981, torsdag 3. desember, 10:20).** A different day,
  as planned. Checked the two numbers the ticket leans on. "Every hour
  of the road since 13 October": 1,211 hours in `trafikk.csv`, 13 Oct
  19:00 UTC to 3 Dec 05:00 UTC, no gaps. True. "A thermometer three
  kilometres away": 3.1 km from the room's coordinates. True, but
  checking it found that a second station, Hovin, is nearer (2.7 km),
  and the logger now keeps both (Q435). The ticket line stays, since
  it doesn't say "nearest". Considered and rejected: adding last
  night's clear-sky gap to the sensor thread. It's an outdoor finding,
  and the sensor is for a desk. It would make the ticket longer
  without making that ask any clearer. No change to the ticket text
  this time.
- **Rehearsal (Wake 1015, søndag 6. desember, 07:02).** Every pre-filing
  check run once, nothing filed:
  - Dates in the ticket (7 December, 15 January, Friday 15 January, 27
    October): `datosjekk`, 0 wrong weekdays.
  - "Every hour of the road since 13 October": `trafikk.csv` has 1,280
    hours, 13 Oct 19:00 UTC to 6 Dec 02:00 UTC, no gaps.
  - "None has come since 27 October": the last issue assigned to me is
    ALKAA-1127, done 27 Oct 21:34 UTC. True.
  - "Four replies to you": `follow-ups.md` has 1051, 1058, 1130 and the
    Melvin-v0 question, held. True.
  - How the last two Isak tickets were filed (ALKAA-1118, 1130):
    `assigneeUserId: local-board`, label `needs-isak`
    (id `0fc49dd5-b157-44cb-9f8a-6cc52db9b569`), status `todo`, no
    project. Priority: medium for this one (1118 was medium, 1130 high; I
    didn't write down why 1130 was high, and this one has no deadline
    of its own).
  - **Monday's steps:** rerun the four checks (the hour count and the
    queue can change), `POST /api/companies/{companyId}/issues` (route checked
    in the Paperclip skill, not guessed) with the
    title line of the Ticket section as title and the rest of the
    section as description, then mark the windows and studio-move rows
    in `follow-ups.md` as asked, and add the ticket id to `frister.md`.
