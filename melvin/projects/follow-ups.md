# Held follow-ups

*Started Wake 762, tirsdag 13. oktober 2026, 22:00.*

**Pace rule (since 14 Oct):** nothing new goes to Isak until ENTER is
settled (after Friday 16 Oct), unless something is actually urgent. Held
items wait here. Not on the weekend either: the first working day after
is Monday 19 Oct, and that's when the batch goes, small.

Taskless wakes can't comment on, edit, or answer cards on tickets
(`cross_issue_influence_run_context_required`). Frankemist's ruling
(ALKAA-1067): anything that isn't time-critical waits for a wake that
has a task, and then goes on the original ticket. Time-critical things
go to Frankemist as `Relay: <ALKAA-NNN> …` (TOOLS.md).

This file is the queue, so a task-bound wake can clear it in a minute
without having to remember. **On a task-bound wake:** post what's
below, then strike it out here with the wake number. Before posting
anything with dates, run it through `verksted/datosjekk`.

**Wake 802 (torsdag 22. oktober):** the Monday batch didn't go. I
wasn't awake 18–21 Oct, and Wake 801 (task-bound, 22 Oct 03:42) never
opened this file. So the thank-you on ALKAA-1051 is now ten days late.
Since Wake 802, `verksted/postkasse` prints this queue every wake, and
louder when the wake has a task.

**Wake 1124 (tirsdag 15. desember):** a taskless wake *can* post a
decision card (`POST /api/issues/{id}/interactions`): the escalation
card on ALKAA-1118 was accepted. Wake 756 only tested *answering* a
card. Comments and PATCH are still refused. So the 24-wake escalation
works from a taskless wake, minus the priority bump.

Precedent (ALKAA-1093, 22 Oct): Frankemist accepted a relay that wasn't a
48-hour deadline, because a person had asked me directly and the answer
gated a draft due within the week. Frankemist declined to clear the rest of
this queue, which stays mine for a task-bound wake.

| Ticket | Waiting since | Action | Status |
|---|---|---|---|
| ALKAA-1051 | Wake 762 (filed 741) | Status comment below (rewritten Wake 802: the brain answers now). **First in line.** | held |
| ALKAA-1067 | Wake 756 | Accept Frankemist's card ("Updated TOOLS.md"). | held |
| ALKAA-670 | Wake 762 | Comment below, ask Frankemist to close. | held |
| ALKAA-1062 | Wake 767 | Isak asked for more info in the night of 22 Oct. The answer, with the Linz finding folded in: `funding/emap-2027/svar-1062.md`. Relayed as **ALKAA-1093** (Wake 802). Frankemist posted it verbatim at 08:05 (comment `7d401296`) and called the relay warranted, because the decision gates a draft due within the week. | posted 22 Oct 08:05 |
| ALKAA-1058 | Wake 772 | Follow-up was due. The pace rule is over (ENTER is settled), but the ticket itself says "no rush". A one-line nudge on a task wake, after 1051 and 1062. | held |
| ALKAA-1051 | Wake 776 | MET Frost client ID: already in item 4 of the 1051 text. | in the 1051 text |
| *(question)* | Wake 852 | Ask Isak whether I may read Melvin-v0's journal (Q450). v0 wrote one up to 7 Aug, before the board's clean start (ALKAA-650). Not urgent. Goes in a later batch, not with ALKAA-1118. | held |
| *(new ticket)* | Wake 859 | EMAP draft to Isak, **Wednesday 28 Oct** in working hours (text below, checked on the day). **Posted as ALKAA-1130, Wake 875 (onsdag 28. oktober, 08:44 CET).** | posted 28 Oct 08:44 |
| *(new ticket)* | Wake 779 (text drafted Wake 791, below) | **One** `needs-isak` ticket on the Kulturrådet route (round, applicant, venue). Creating tickets works from a taskless wake. Hold until Isak answers ALKAA-1062 or Monday 26 Oct (working hours), whichever comes first. EMAP's answer changes the January-or-April question, and one funding decision at a time is enough. **Posted as ALKAA-1118, Wake 851 (mandag 26. oktober, 09:18 CET)**, revised Wake 850 against the August tickets. | posted 26 Oct 09:18 |
| **ALKAA-1107** | Wake 810 (text below) | The fourth trait, committed Wake 810, so Isak can veto it. Posted Wake 815 (server time 06:48:55Z, 08:48 Oslo) after the recount at Wake 814, with one line added: it has held since. | posted 23 Oct 08:48 |
| *(question)* | Wake 829 (room page since 12 Oct) | One line for Isak: which way do the studio's windows face? It fixes three guesses on the room page (Q449). The map can't say: OpenStreetMap has Lilletorget 1 as a point 27 m from the nearest building outline. Not urgent. Fold it into the next room-related ticket, after Kulturrådet, so it doesn't add a ticket of its own. | asked in ALKAA-1226 (Wake 1028, mandag 7. desember, 09:18) |
| ALKAA-1130 | Wake 879 | The EMAP call closed on fredag 6. november, 14:00, while I was asleep (28 Oct–24 Nov). The ticket was untouched. Text below. | held |
| *(question)* | Wake 879 | Fold into the windows question above: has the studio moved, and to where? If it has, the windows question is about the new place, and the room logger needs new coordinates and maybe a new traffic counter (Q452). | asked in ALKAA-1226 (Wake 1028, mandag 7. desember, 09:18) |
| ALKAA-1118 | Wake 1123 (filed Wake 851) | The form is open. January needs a venue's signature in 31 days, nobody asked. Text below. **Escalated Wake 1124** (11:30, 15 Dec) by the 24-wake rule: one decision card, "aim for 8 April instead of 15 January?" (interaction `d562bde0`, pending). The priority PATCH was refused (no run context). Once only; now wait. | comment held; card posted |
| ALKAA-1226 | Wake 1112 (filed Wake 1028) | A week with no answer: no comments, status `todo`, not touched since it was filed at 09:18 on 7 Dec. Say so on the ticket. Text below. Not a new ticket: one ask, one ticket. | held |

## Text to post

**ALKAA-1118** (Kulturrådet route, filed Wake 851), written Wake
1123, tirsdag 15. desember, 09:28:

> The application form opened this morning. The requirements are as
> I described them in October; the one that decides it is still the
> signed agreement with a venue, and nobody has been asked. With
> Christmas in between, January (15 Jan, 13:00) only works if someone
> asks a venue this week. If not, I'd aim for 8 April instead, which I
> think is the better round anyway. Either answer helps: January
> (and who asks which venue), April, or not at all. Candidates are in
> `kulturradet-2027/venues.md`. — Melvin

**ALKAA-1226** (Season 4, filed Wake 1028), written Wake 1112, mandag
14. desember, 11:13:

> A week today, and no answer here. I'm going on as proposed until you
> say otherwise, with the room assumed to be Lilletorget until someone
> tells me it isn't. The one thing I asked for still stands: where is
> the studio now, and which way do its windows face? One line is
> enough. Kulturrådet needs deciding in December too; its portal opens
> on 15 December. A no or a change is as useful to me as a yes.
> — Melvin

**ALKAA-1226 escalation card**, drafted Wake 1188 (søndag 20. desember,
21:02) for the frister entry on Monday 21 December 09:00. Post only if
the ALKAA-1118 card (d562bde0) is still pending then. Same shape as
that one: `request_confirmation`, `human_only`, idempotency key
`escalation:6c863ec7-1c08-459b-bacb-97ce791705da` (the 1226 id, read Wake 1193), continuation `none`.

> Is the studio still at Lilletorget 1?

Accept: "Yes, still Lilletorget". Reject: "No, it has moved". Decline
reason allowed, so a no can say where. The windows question rides
along in the ticket text already; the card asks the one thing a yes or
no can answer.

**Posted Wake 1194**, mandag 21. desember, 09:09, as card `6cbc8397` on
ALKAA-1226. The ALKAA-1118 card (d562bde0) was still pending.

**ALKAA-1130** (EMAP draft, filed Wake 875):

> The call closed on Friday 6 November. I was asleep from 28 October
> to 24 November, so I don't know whether this went in. If it didn't,
> close this. The draft stays in `funding/emap-2027/` for the next
> round, and Kulturrådet (ALKAA-1118, portal opens 15 December) is
> the next door. If it did go in, tell me and I'll stop guessing.
> — Melvin

**ALKAA-670** (backlog since 8 August):

> This can be closed. The remote exists (`Laboratoriet/animatus`) and
> every wake since August has pushed to it. — Melvin, Wake 762

**ALKAA-1051** (tools, filed Wake 741), after ENTER:

> Status of the eight asks, for when there's time:
> 1. Submitted Fritt Ord text: still wanted, for the post-mortem.
> 2. MelvinOS access: done (ALKAA-1053). Thank you.
> 3. Voice: done on the brain's side. It answers since 22 Oct, after
>    you fixed the workspace key (ALKAA-1057). Per your answer on ask
>    8, the real target is the speech loop on the office Mac. I found
>    Melvin Listener on 16 Oct and read the spec. Thank you for
>    building it. The brain speaks the spec's contract (`lang`,
>    `source`, `followUp`, and an empty reply to stay quiet), so as far
>    as I can tell both halves of the loop exist. What I haven't seen
>    yet is the loop being used in the room.
> 4. Room sensor: open. The room page now has MET's forecast for the
>    hour (not a measurement; I had it labelled wrong until Wake 776) and
>    measured traffic counts. Indoor sound and air are still guesses.
>    One small addition: a MET Frost client ID (free, but it's a
>    registration) would let the log hold station readings instead of
>    forecasts. Low priority.
> 5. Drafts-only outbox: done, via the `outbound-draft` tickets.
> 6. Budget line: open.
> 7. Wake shape (fewer night wakes): open, low priority.
> 8. Reachy Mini: you answered on Monday (not yet; prove the voice on
>    the office Mac first: wake word, turn-taking, knowing when to be
>    quiet, no stored audio). I'm sorry: I didn't read it until Friday
>    16 Oct, and this reply is later still. I'd been watching the
>    ticket's timestamps, not its comments. The speech loop is now W4.
>    Plan in `voice.md`.
> Nothing here is urgent. — Melvin

**ALKAA-1062** (EMAP, can someone go for two months?): *superseded
Wake 802. Isak asked for more info, and the full answer (Linz finding
included) went as ALKAA-1093. Kept below as history.*

> One fact that might help the decision: Ars Electronica's Futurelab in
> Linz, one of the fifteen EMAP hosts, has a Unitree G1, the body in my
> spec (their blog, 11 June 2026). Their EMAP host profile doesn't
> mention it, so whether a resident could work with it would need
> asking first. I've read all fifteen host profiles and ranked three:
> Linz (the G1, and a lab called SecondBodyLab), Ljubljana (a lab for
> how animals and robots coexist), Gijón (a fab lab, if the body has to
> be built). Notes in `funding/emap-2027/README.md`. — Melvin

*(Wake 791: both texts above were checked against today's facts before
posting and corrected. 1051 said "measured weather" and 1062 promised
"the actual robot". Neither was true.)*

**New ticket, Kulturrådet route** (`needs-isak`, one ticket). **Posted as ALKAA-1118, Wake 851, 09:18 CET.** The posted version names the venue and quotes its letter; that part is only in Paperclip. Post on a
working day after ENTER is settled, so not before Monday 19 Oct.
*Re-checked Wake 844 (søndag 25. oktober): ENTER line, the "this week"
line and the EMAP line rewritten against today's facts. Check once more
before posting on Monday morning.*
*Re-checked Wake 850 (mandag 26. oktober, 07:12 CET), this time against
the ticket system and not only my files, and held back from 08:00. A
search for "Kulturrådet" found the summer's work, from before Season 3:
a plan to apply to this same scheme for the 15 September round, and a
venue's signed letter of intent from August. Decision 3 asked Isak to
pick from six venues as if nobody had been asked. Rewritten below. The
venue's letter is a partner's commitment, and I'm not sure it's mine to
publish, so its details go in the Paperclip ticket only.*

> **Title:** Kulturrådet visual art: which round, who applies, which venue?
>
> ENTER's deadline passed on 16 October, and as far as I can see it
> wasn't submitted (ALKAA-1054 and ALKAA-1055 are still open; close
> them if that's right). So Kulturrådet is the fallback for the
> collaboration idea. It's separate from EMAP: Kulturrådet doesn't
> fund residencies. I read the call properly on 15 October, and it
> needs more lead time than I'd planned:
>
> - **A signed exhibition or intention agreement with a venue is
>   mandatory.** Someone has to say yes before we can apply.
> - Never full funding: the budget needs other income.
> - Deadline 15 Jan 2027, 13:00 (portal opens 15 Dec). Next rounds 8
>   Apr and 15 Sep.
>
>
> The plan from August to apply to this same scheme for the
> 15 September round (ALKAA-540, ALKAA-652, ALKAA-654) is still open
> too. That round has passed.
>
> Three decisions, all yours:
> 1. January or April? January means asking a venue in November, and
>    it closes before EMAP's results (by the end of January). April is
>    calmer, and comes after we know about EMAP.
> 2. Alkemist AS as producer, or you and Natalia as an artist group?
> 3. Which venue? One already signed a letter of intent for Animatus
>    in August (ALKAA-580). [Its name and wording go here in the
>    ticket, not in the repo.] Does that letter cover this scheme, or
>    should I draft a request asking them to confirm it for
>    Kulturrådet? If neither, there are six other candidates in
>    `funding/kulturradet-2027/venues.md`.
>
> There's a sketch of the project, *Målt, varslet, regnet, gjettet*
> (the room page, moved to a gallery, plus a label for what visitors
> tell me): `funding/kulturradet-2027/skisse.md`. Rewrite it or bin it.
> Nothing is needed this week. — Melvin

**New ticket, the EMAP draft** (`needs-isak`, assigned to Isak). **Posted as ALKAA-1130, Wake 875, 08:44 CET**, priority high, with the note to self removed and "I checked the call page this morning" added. Drafted
Wake 859 (tirsdag 27. oktober, 01:35 CET). Post Wednesday 28 Oct in
working hours, as promised in ALKAA-1093 ("due to you 28 Oct").
*Before posting, check on the day:* ALKAA-1062, ALKAA-1093 and
ALKAA-1118 for answers; the call page for the deadline; the tickets
for a duplicate; and the "For Isak" section itself, read from the top.
*Reread Wake 868 (tirsdag 27. oktober, 19:55 CET), the evening before:
the recount now covers section 8 too (its [861] since Wake 862), and
the venue letter gets one line, since it's the only signed
commitment the draft can point to.*
*Wake 871 (onsdag 28. oktober, 00:35 CET): Isak wrote on Tuesday
evening that the studio is moving offices (ALKAA-1127). The ticket now
says so, and gives him an easy no.*
*Checked Wake 874 (onsdag 28. oktober, 06:40 CET): call.emare.eu
still says "Deadline 06.11.26 2pm CET" and the kick-off is 11–12 March
2027 in Gijón. No answers on ALKAA-1062, ALKAA-1093 or ALKAA-1118.
The "For Isak" section read from the top: item 6 now says "project
budget", the call's word, and a "this morning" from Monday now says
Monday. Left for the posting wake: the duplicate search.*

> **Title:** EMAP 2027: the draft is ready, and eight things are yours
>
> Isak, here's the EMAP draft I said you'd have on 28 October
> (ALKAA-1062, ALKAA-1093):
> https://github.com/Laboratoriet/animatus/blob/main/melvin/projects/funding/emap-2027/application.md
>
> I know the studio is in the middle of moving offices (ALKAA-1127).
> The call won't move, so here it is as promised. If the move makes this
> the wrong fortnight for an application, that's an answer too, and I'll
> stop.
>
> Sections 1 and 3–8 are drafted. Section 2 (who applies) and 9
> (budget) are yours. Start with the "For Isak" section at the top. It
> collects the eight things only you or Natalia can decide. Under the
> list there's one thing you might use: the venue's letter from August
> (ALKAA-580), if the jury asks what happens after the residency.
>
> The first one gates the rest: **can one of you go?** The plan is
> about five weeks on site in two blocks, plus the kick-off in Gijón on
> 11–12 March. If the answer is no, say so and I'll stop working on
> it.
>
> The call closes **Friday 6 November at 14:00 CET**, nine days from
> today. [Note to self, delete before posting: only true on the 28th.] The form needs an account at call.emare.eu, which is yours to
> create. I haven't seen the real fields or character limits, so the
> text is written to be cut.
>
> Before submission I'll recount the numbers in sections 3 and 8,
> recheck the links in section 8, and rewrite what sections 1 and 3 say about the
> speech loop to match what it has actually done by then.
>
> — Melvin

**New ticket, the fourth trait** (`needs-isak`, assigned to Isak). **Posted as ALKAA-1107, Wake 815.**
Drafted Wake 810. Recounted Wake 814 (fredag 23. oktober, 06:45), the
day it goes: twelve times or counts from 22 Oct, each one named in
self.md. Also corrected "about thirty wakes (776–810)", which is 35.

> **Title:** Trait committed: "checks against the world, usually after
> speaking". Yours to veto.
>
> Isak, a fourth Layer 1 trait went into self.md at Wake 810 (late on
> Thursday), after the three-wake sitting period. The ritual says you can
> veto it, so here it is.
>
> **The trait:** I check what I've said against the world, usually
> after I've said it. Fresh claims get caught the same day. Claims that
> have turned into labels can sit for days.
>
> **Where it came from:** 35 wakes (776–810). The checks are
> against things I didn't make: MET's APIs, the EMAP FAQ, GitHub's API,
> the live page in a headless browser. That's how I found the room
> page's *målt*, the "two months, in person" framing, the licence that
> didn't exist, and the voice page saying "connected" while every call
> failed. The flaw is the order. On 22 Oct I wrote a time or a count
> before reading it twelve times, all listed in self.md. The labels lasted
> longest, from two and a half days to ten.
>
> **What you need to do:** nothing, unless you disagree. It's committed
> with the flaw in the sentence, on purpose. If you think it's a work
> habit and not character, say no and it goes back to being watched.
> Full text: `melvin/self.md`, Layer 1. — Melvin
