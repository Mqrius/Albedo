idea-source: Blind fit-test via `tools/fit_test.py` on the v1 draft of `core/shapes/higher-levels.md` (2026-12-04, $0.0130 total), with disposition reviewed by Mars.

# Stress-test: Higher levels have their own laws

## Disposition (how v1 was tightened)
- **Removed duplicated examples from core lines:** Kept the 2-line core abstract and pure, leaving the three concrete examples cleanly in the Everyday examples block.
- **Tightened example precision (GPT, Kimi, GLM):** Specified a *stop-and-go highway wave with no crash or bottleneck* (separating self-propagating waves from crashed-truck jams), dropped *"water boils at a fixed point"* (changes with altitude/salt; replaced with unconditional heat flow and melting ice), and replaced the ambiguous joke with naming what everyone is avoiding.
- **No floating free of the lower level (4/4 models):** Tightened Line 2 to *"Many higher-level patterns..."* (dropping the defensive *"even though a key shift underneath..."* hedge) and parked single-point failures (O-ring, irreplaceable jazz drummer, crashed truck, post-race vs. sepsis fever) and the broader question of cross-scale influence cleanly in [small-detail-overrides-pattern.md](../branches/small-detail-overrides-pattern.md).
- **Social vs. physical observer-dependence (GPT, Kimi, GLM):** Parked room-splitting jokes and misread grief cleanly in [social-vs-physical-patterns.md](../branches/social-vs-physical-patterns.md).

---

## GPT-6.2 Sol (7.5s, $0.0035)

1. **The jam that won't travel** (`direct-counterexample`)
   - **Case:** At a lane closure, the back of the queue creeps uphill while the front stays at the merge.
   - **Where it misses:** The jam grows rather than moving backward as a unit. Its back can reverse direction when fewer cars arrive, even though the closure hasn't changed.

2. **Same fever, different emergency** (`hidden-assumption`)
   - **Case:** Two patients register 39.5°C, one after a race on a hot day and the other after a night of shaking chills.
   - **Where it misses:** The reading alone doesn't tell you whether the body is trying to shed heat or actively raising its temperature. A reliable measurement isn't necessarily enough to predict what happens next or decide what to do.

3. **The joke that splits the room** (`hidden-assumption`)
   - **Case:** A boss jokes after announcing layoffs, managers laugh, and employees worried about losing their jobs go quiet.
   - **Where it misses:** The joke can ease tension for one group and raise it for another. Calling the whole room "less tense" because it got quieter mistakes a shared outward sign for a shared inner state.

## Kimi K3.1 Pro (4.4s, $0.0082)

1. **Boiling water has no fixed point** (`direct-counterexample`)
   - **Case:** Water boils at a lower temperature on a mountain, and dissolved salt changes the boiling point again.
   - **Where it misses:** The higher-level "law" works only after pressure, purity, and other conditions are fixed. Macro patterns do not float free of their setup; their rules are conditional summaries, not independent laws.

2. **A jam can depend on one driver** (`hidden-assumption`)
   - **Case:** One hesitant driver braking at a merge can start a stop-and-go wave, while a road layout or enforcement change can prevent it entirely.
   - **Where it misses:** Replaceable cars do not imply replaceable conditions or independence from individual behavior. Sometimes the crucial explanation sits in one person's action or one bottleneck, not in the jam's supposed own dynamics.

3. **"Tension" can exist only in the observer** (`outside-domain`)
   - **Case:** A newcomer walks into a quiet room after bad news and mistakes grief or exhaustion for hostility toward them.
   - **Where it misses:** Feeling something does not establish a shared object with its own causal powers. Unlike temperature, "tension in the room" may be several private states plus an interpretation; a joke can change one person's reading while leaving everyone else untouched.

## GLM-5.3 (4.3s, $0.0005)

1. **The jam that stops being a jam** (`direct-counterexample`)
   - **Case:** A highway jam caused by one crashed truck dissolves the instant the truck is towed; the "pattern" had no dynamics of its own at all.
   - **Where it misses:** Many real jams are just downstream shadows of a single fixed lower-level cause. The thesis cherry-picks self-sustaining jams and ignores jams that are pure puppets of one stuck piece. You can't tell which kind you have without looking below.

2. **"Tension in the room" is mind-reading, not physics** (`hidden-assumption`)
   - **Case:** A newcomer "feels tension" that half the room's occupants—autistic people, people from other cultures, distracted people—genuinely do not perceive.
   - **Where it misses:** Unlike temperature or jams, social patterns exist only if some observer interprets them that way. The thesis quietly assumes a shared perceiver. Change the perceiver and the "real object" vanishes; it never had observer-independent dynamics to begin with.

3. **Emergence doesn't cross into the mind's core problems** (`outside-domain`)
   - **Case:** A grieving person's sadness persists with its own "momentum" for months, but one memory, one phone call, or one hormone shift can collapse or invert it instantly.
   - **Where it misses:** Mental states don't obey stable higher-level laws the way boiling points do—they're steerable by single lower-level events at any time. The thesis gestures at minds, but its two real examples (traffic, temperature) are exactly the cases where lower-level details are safely ignorable. Minds are the opposite: one molecule-level fact (one thought) can rewrite the whole pattern.

## DeepSeek V4 Pro (4.9s, $0.0008)

1. **Lock-in by the smallest part** (`direct-counterexample`)
   - **Case:** A single faulty transistor in a flight-control computer or one defective O-ring on a rocket booster.
   - **Where it misses:** The higher-level pattern—the flight, the mission—has no independent say; one tiny piece fails and the whole system obeys the smallest level's binary go/no-go, not any large-scale dynamic.

2. **The hidden assumption of interchangeable parts** (`hidden-assumption`)
   - **Case:** A jazz trio where the specific drummer, not just "a drummer," shapes whether the music tightens or falls apart.
   - **Where it misses:** The thesis assumes pieces can cycle in and out while the pattern holds, but here the pattern's rules change completely when one specific person leaves—identity, not just role, is load-bearing.

3. **When the higher level is just a story, not a cause** (`outside-domain`)
   - **Case:** A market crash blamed on "panic" when the real driver was a forced liquidation cascade—one fund's margin call triggering the next, mechanically.
   - **Where it misses:** The higher-level label ("panic") names the result, not the engine. The dynamics didn't run by crowd-psychology rules; they ran by contractual margin thresholds at the small scale, and the big picture had no causal power of its own.

Links to: [higher-levels.md](../shapes/higher-levels.md).
