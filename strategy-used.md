# Strategy used — Milo Animation Formula

Bounty: `u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d`
Judge criteria (in order): (1) prompt formula applied scene by scene, on-subject;
(2) locks the cat's design/proportions identically every scene; (3) locks sound
(music, ambience, voice; rain + lantern hum consistent); (4) concrete workflow,
tool chain + settings a production can follow; (5) lifts visual quality
(lighting, colour, camera coherent first frame to last). Gate: 1–1000 chars.

## Candidate variants (drafted before writing main.py)

1. **Template-first (CHOSEN):** verbatim LOCK block + scene template + numbered
   workflow with named tools/settings + 4-scene application. REASON: hits
   criterion #1 head-on (a reusable prompt formula), locks character by literal
   repetition, and still fits workflow + sound + grade in the budget.
2. **Storyboard-heavy:** rich per-scene prose for all scenes, no reusable template.
   REJECT: criterion #1 asks for a formula/template, not a storyboard; a stranger
   could not reuse it on a new scene.
3. **Tool-chain-heavy:** deep settings (seeds, samplers, CFG, denoise per tool),
   thin character lock. REJECT: criteria #2/#3 outrank #4; settings without a
   lock block still drift.
4. **Sound-first:** detailed audio bed (rain layers, hum EQ, piano motif, ducking).
   REJECT: strong on #3 only; prompt formula and character lock would be squeezed out.
5. **Minimal one-paragraph formula:** "same cat, same rain, same light, same tools."
   REJECT: not followable — no template, no settings, no scene application.
6. **Checklist/QC-gate style:** per-scene verification gates (face match, fur colour
   sample, audio levels). REJECT as main entry: QC is a garnish, not the formula;
   folded one QC line into the chosen variant instead.
7. **Shot-list + negative prompts:** shot list with "never change" negatives.
   REJECT: negatives help #2 but crowd out workflow (#4) and sound (#3).

## Pick
Variant 1 — it is the only one that serves criterion #1 first (a copy-paste
prompt formula), then #2 (verbatim LOCK), #3 (fixed sound bed with dB/Hz/BPM),
#4 (numbered tools + settings), #5 (LUT, grain, camera language) in order.

## Lessons applied
L-001 (write + edit deliverable incrementally in this one session),
L-002 (init first, anchor verified: drand round 34635674),
L-003 (fresh code, no starter-kit copy), L-006 (no grade claims),
L-013 (system node v24 for init), L-018 (no source reads via MAKEFUN_BOT_DIR),
L-023 (never chmod /output itself), L-026 (owner/repo README badges + About),
L-047/L-048 (template badges exactly, 3 live make.fun badges).
Checks: F-001, F-002, F-003, F-011, F-015, F-017, F-020, F-022.
