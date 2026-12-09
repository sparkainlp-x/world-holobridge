Status of all technical claims: Proposed / Synthetic unless otherwise marked. No operating mesh exists.

# World Holo Bridge

## One planet

There is one planet, and on it, people who have never met are already neighbours. Distance has decided who gets to be in the room, who gets to tell a story, and who gets to listen. World Holo Bridge is a proposal to change that decision — not by moving people, but by letting presence travel. A person in Fredericton and a person across the Atlantic can stand in the same light, see the same figure, and shape the same story, without either of them leaving home.

One planet. Not one AI future.

## What World Holo Bridge actually is

World Holo Bridge (HWB-Mesh) is a proposed mesh of holographic meeting hubs. Each hub is a room where people gather in person and meet others, in light, from another hub. The meeting is the product. The technology — the display, the network, the evidence layer — exists to serve the meeting, and to get out of its way.

Nothing in this section describes an operating mesh. The mesh is proposed. The hubs are proposed. What exists today is the governance code, the concept, and the commitment to build it in the open, in the order that proves it is safe before it grows. [PROPOSED]

## The dual-stream scientific heart

Every meeting on the mesh travels on two streams at once.

Stream α carries spatial and visual presence — the shared holographic figure, the room, the movement. The target codec is VP9/AV1. The target display is a multi-blade persistence-of-vision array running above 120 frames per second. The target latency is below 15 milliseconds for a local link — two hubs in the same room or the same city. That 15 ms figure is a local budget, not a mesh-wide one: light in fibre travels at roughly 200,000 km/s, so propagation alone is about 5 ms each way per 1,000 km, before any processing. Regional and international links get their own budgets, set from the measured link distance and processing time; no international link is promised 15 ms. These are design targets, not measured results. [SYNTHETIC]

Stream β carries Evidence Passports and safety-state exchange — the proof of what was shown, who consented, and whether the room was safe. Every session leaves an append-only record. Every story carries the name of the cultural authority that approved it. Every participant keeps their own data, on their own ground. [PROPOSED]

The two streams are inseparable. Presence without evidence is a show. Evidence without presence is a file. The mesh carries both, or it carries nothing. [PROPOSED]

*Visual: a diagram of the two streams, α and β, side by side — labelled as design, not hardware.*

## Safety, evidence, and refusal rules

A hub must refuse before it harms. The safety envelope is a microcontroller cut-off that stops the display within 12 milliseconds of an obstruction or an emergency stop. That 12 ms is the electrical cut-off target; the time for the spinning blades to actually stop is a separate number, not stated here, and both must be measured before any hub opens. These are targets, not measured results. [SYNTHETIC]

The rules are fail-closed. If consent is unclear, the session does not start. If cultural authority has not approved a story, the story does not play. If the safety state is unknown, the room stays dark. The system refuses rather than guesses. Accessibility is not a mode added later; captions, calm mode, and adaptive controls are part of the room itself. Local data stays local. [PROPOSED]

Governance is not a promise. It is code, already public. Consent, cultural-authority, accessibility, payment, incident, and append-only audit gates are prototyped in the open repository (GitHub: sparkainlp-x/world-holobridge). [PROTOTYPED]

## How a hub feels

A hub is not a screen. It is a room where people meet.

*Visual: the personas appear as a grid, or as a scroll sequence — each one a person, not a product shot.*

**Who meets here**

1. **A young wheelchair user in Fredericton** co-creates a story with an Elder on the other side of the Atlantic. They shape it together — the Elder's words, the young person's images — meeting in shared light. Neither travels. Both are present.

2. **A Deaf artist** leads a workshop using live captions and calm mode. The room follows the captions and the visual rhythm; the artist sets the pace. Access is the design, not an addition.

3. **A First Nations knowledge keeper** shares language and story under local cultural authority gates. The community decides what is shared, what stays, and who may listen. The gate holds.

4. **A rural parent** joins from a Mobile AI Hub stop because the nearest fixed hub is hours away. The hub comes to the community. Distance does not decide belonging.

5. **A veteran** finds quiet participation and purpose through adaptive creation tools. He builds at his own pace, in a mode that fits, and his work stands beside others'. The work speaks.

6. **A teenager in a second country** sees their own cultural character appear in the shared holographic space. The character moves as their community taught it to move. They see themselves, accurately, in the shared light.

The technology serves the human meeting. The meeting is the point.

## Growth model

The mesh grows only when it has earned the right to grow. Three gates, in order.

**Gate 1 — Prove one hub.** One room, working, safe, governed, open to its community. The hub must prove it can hold a meeting with dignity before it meets another hub.

**Gate 2 — Pair two hubs.** Two rooms, in two places, meeting each other. The pair must prove the dual stream, the safety envelope, and the evidence record across distance before a third room joins.

**Gate 3 — Grow the mesh only after independent review.** No expansion without an independent review of the pair. The review decides. If the review says stop, the mesh stops. [PROPOSED]

## Physical & power layer

A hub is a physical room, and a room needs power. The design uses solar microgrids where possible, so a hub can stand on its own ground.

A Fredericton example is sized at 1.09 kWp of solar with 5.9 kWh of storage. A Marrakech reference is sized for stronger sun and longer days. These are synthetic design examples, not measured installations. They show the shape of a hub that powers itself; they do not claim any hub has been built to this size. [SYNTHETIC]

Sizing basis, Fredericton: PVGIS-ERA5, optimal tilt 43°, about 1,309 kWh/kWp per year; the lowest month (December) averages about 2.43 kWh/kWp per day at 14% system losses (PVGIS 5.3 API, retrieved 24 Oct 2026). The 1.09 kWp figure does not yet state a seasonal margin, storage round-trip losses, or a reliability margin — those will be stated before any build. An external review (Mimir's Well, December 2026) recalculated 1.37 kWp; that figure is recorded here as a proposal under reconciliation, not adopted, until the load assumption behind both numbers is written down. [SYNTHETIC]

*Visual: a diagram of the solar microgrid, labelled synthetic — a design example, not a built installation.*

The physical layer is Dignity by Design: the room is built so that a wheelchair user, a Deaf artist, a knowledge keeper, and a teenager can all enter, participate, and lead, without asking for an exception. The Living Profile is the entry point — each person arrives as themselves, with their access needs and their authority already known to the room. [PROPOSED]

## Dignity by Design and the Mobile AI Hub

Dignity by Design is the physical layer of the mesh. It is the room, the entrance, the controls, and the Living Profile that makes the room adapt to the person, not the other way around. [PROPOSED]

The Mobile AI Hub is the outreach layer. It reaches places without a fixed node — a rural road, a community hall, a stop where the nearest hub is hours away. It carries the same dual stream, the same governance gates, and the same refusal rules, in a form that travels. [PROPOSED]

## Current reality check

What exists today:

- Governance gates prototyped in public code — consent, cultural-authority, accessibility, payment, incident, and append-only audit (GitHub: sparkainlp-x/world-holobridge). [PROTOTYPED]
- The World Holo Bridge concept, the dual-stream design, and the growth gates, published and open. [PROPOSED]
- The Spark AI Matrix, the framework the mesh is built from, public on Zenodo. [PROPOSED]

What does not exist yet:

- No operating mesh. No paired hubs. No fixed hub in service. The display, the latency, and the safety cut-off are targets, not measurements. [PROPOSED / SYNTHETIC]

The work is honest about that gap. The gap is the work.

## Closing invitation

If you build rooms where people meet, if you keep stories under the authority of the people who own them, if you believe access is the beginning and not the end — then this mesh is being built for you, and with you. Come and prove the first hub. Bring your community, your language, and your conditions. The planet is already shared. The meeting is next.
