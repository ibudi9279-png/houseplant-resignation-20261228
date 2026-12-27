# Build log — houseplant resignation (28 Dec 2026)

Gate: UTF-8 text, 1-200 characters, not only whitespace; one line, plant
quitting its owner, one specific grievance. Target 80-140 bytes.

## Candidates scored against the winner pattern (FOKUS MENANG)

Scoring per candidate: Quote/Audit discrepancy (0-2: exact owner quote = 1,
quote plus logged-vs-received audit numbers = 2) + Witness proof only the
plant knows (0-1) + exact Time/date (0-1) + named second Actor (0-1) +
already-Moved consequence (0-1) + short Close <=6 words (0-1). Max 7.

1. "I resign: you told Priya 'I water her Sundays,' but your app logged 47
   and my roots got eight; she moved me at 6:04. Keep the app." (130B)
   Q/A=2 (quote + 47 logged vs eight received) W=1 (roots) T=1 (6:04)
   A=1 (Priya) M=1 (already moved) C=1 ("Keep the app.") = **7/7 WINNER**
2. "I resign: at 9:04 you told Dana 'she thrives on neglect,' then gave my
   Sunday water to the fern; Dana moved me to her sill at dawn." (131B)
   Q/A=1 W=1 T=1 A=1 M=1 C=0 = 5/7 — fern rivalry dilutes the grievance.
3. "You called me 'low-maintenance' to Marco at 8:12, then skipped March;
   Marco already bought my bigger pot - consider this my notice." (131B)
   Q/A=1 W=1 T=1 A=1 M=0 (pot bought, plant not moved) C=1 = 5/7.
4. "I resign: your plant app says 'watered' 31 times, my soil says four;
   Priya read the log at 7:30 and already cleared her windowsill." (131B)
   Q/A=2 W=1 T=1 A=1 M=0 (sill cleared only) C=0 = 5/7 — audit without exit.
5. "'She loves the dark corner,' you told June at 6:40; I leaned so hard
   toward the hall light June took me home Tuesday. I resign." (127B)
   Q/A=1 W=1 T=1 A=1 M=1 C=1 = 6/7 — strong, but no audit discrepancy and
   the resignation lands last instead of first.
6. "I resign: you misted the fake fern at 7:05 and called me 'dramatic' for
   wilting; the fern and I swapped places last night." (122B)
   Q/A=1 W=1 T=1 A=0 (fern unnamed) M=1 C=0 = 4/7 — witty, no named actor.
7. "At 11:48 you poured leftover coffee in me and told Sam 'plants love
   it'; Sam smelled my soil Sunday and moved me out. I resign." (127B)
   Q/A=1 W=1 T=1 A=1 M=1 C=1 = 6/7 — coffee grievance fresh, but "moved
   me out" is vaguer than a named new home and the proof is smell, not audit.
8. "I resign: 'rainwater only,' you promised Ana, then used icy tap water
   14 Fridays; Ana's jug is already by my pot." (113B)
   Q/A=2 W=1 T=0 A=1 M=0 C=0 = 4/7 — cold-tap grievance is in the brief's
   own examples, so it reads stock.
9. "You told Leo 'she is basically plastic' at 9:17 and stopped watering me
   in June; Leo watered me, saw new leaves, and kept me. I resign." (135B)
   Q/A=1 W=1 T=1 A=1 M=1 C=1 = 6/7 — "basically plastic" is good; no audit.
10. "I resign: my tag said 'bright indirect light,' you put me behind the
    TV in March; Maya found me at 4:02 and already repotted me." (128B)
    Q/A=1 W=1 T=1 A=1 M=1 C=0 = 5/7 — tag quote is not the owner's words.
11. "'I talk to her daily,' you told Ruth at 8:03 - you talked to the
    router; Ruth heard my dry leaves Friday and took me. I resign." (127B)
    Q/A=1 W=1 T=1 A=1 M=1 C=1 = 6/7 — grievance is about talking, not care;
    judge weighs plant-true grievance.
12. "I resign: you rotated everyone but me, so I grew one-sided toward
    Priya's window; at 5:44 she turned me, and kept me facing her way." (132B)
    Q/A=0 W=1 T=1 A=1 M=1 C=0 = 4/7 — no quote, soft close.

Winner #1 is the only 7/7: literal resignation first, exact owner quote,
audit discrepancy (47 logged vs eight received), witness proof in the roots,
exact time 6:04, named second actor Priya who has already moved the plant,
and a three-word close that leaves the owner with the lying app. One
grievance only: chronic under-watering hidden by a watering app.

## Tests

- `MAKEFUN_OUTPUT_DIR=<tmp> python3 -P -s main.py` run twice to separate
  temp dirs: exit 0 both, outputs byte-identical, 130 bytes/chars, no
  trailing newline, inside the 1-200 gate.
- Guard negative test: empty, blank, 201-char, and two-line strings all
  rejected by the guard logic; guard tightened after first test to also
  reject stray leading/trailing whitespace and carriage returns, retested
  byte-identical.
