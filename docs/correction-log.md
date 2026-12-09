# Correction log

A dated public log of corrections and revisions to the World Holo Bridge documents and code. Newest first. Each entry says what changed, why, and what is still open.

## 2026-12-09 — Latency budgets, solar sizing, safety cut-off (external review)

Trigger: a critical review by Mimir's Well / The Court of the Synthetic (December 2026), 20 recommendations on the public materials.

- Latency (`docs/world-holo-bridge-section.md`): the "below 15 milliseconds" target is now scoped — local link only. Regional and international links get their own budgets, set from the measured link distance and processing time. No international link is promised 15 ms. The 15 ms figure was never a measurement; it was and remains a design target. [SYNTHETIC]
- Solar (`docs/world-holo-bridge-section.md`): the sizing basis is now stated (PVGIS-ERA5 Fredericton, optimal tilt 43°, about 1,309 kWh/kWp per year; December about 2.43 kWh/kWp per day at 14% losses). The review's recalculated 1.37 kWp is recorded as a proposal under reconciliation, not adopted. Still open: seasonal margin, storage round-trip losses, reliability margin, and the load assumption behind both numbers.
- Safety cut-off (`docs/world-holo-bridge-section.md`): the 12 ms figure is now stated as the electrical cut-off target only; the mechanical stopping time of the blades is a separate number, not yet stated, and both must be measured before any hub opens.
- Evidence register (`docs/evidence-register.md`): status ladder added (proposed / simulated / demonstrated / independently validated); nothing in the repository is independently validated.
- Already stated, not changed: the audit log blocks edits through SQL only and the database file is not tamper-proof (register row C26) — the review's point on append-only versus tamper-resistant storage was already in the register.

## How to read this log

A correction here changes the document, not the past. Superseded figures stay in the git history; this log says what replaced them and why.
