# Hold Strong: holiday maintenance block (design)

Written 2026-12-06. Approved by: Jeff, 2026-12-06. Rachel's review of the program content is still pending.

## Intent

Keep what clients built in Build & Restore through the holidays. Keep the basics. The goal is maintenance, not progress: the same weights, less volume, fewer days. A bigger block launches for the New Year on Jan 4, 2027.

## Goals, non-goals, anti-goals

- **Goal:** clients finish the holidays at roughly their Build & Restore strength and muscle.
- **Goal:** a week that still counts even when travel or family takes a day.
- **Non-goal:** progression, new lifts, or hitting failure.
- **Anti-goal:** a plan that looks like failure when someone misses a session. Three fixed days over Christmas would do that.

## Approaches considered

| Approach | Trade-off | Decision |
|---|---|---|
| A. 2 full-body days per week | Less stimulus than 3 days, but easy to keep up over the holidays. No template changes. | **Picked by Jeff, 2026-12-06** |
| B. Keep Lower / Upper / Full at half volume | Familiar, but 3 fixed days is the hardest to keep up | Rejected |
| C. 2 required days plus an optional third | Suits everyone, but adds an "optional" state to the template and to completion tracking | Rejected: complexity this block doesn't need |

## The block (Claude's proposals, marked; correct anything)

- **Name and slug (Claude's call):** Hold Strong, `hold_strong`. Files `hold_strong_week1.html` to `hold_strong_week4.html` in the repo root.
- **Dates:** 4 weeks, Mon Dec 7, 2026 to Sun Jan 3, 2027. No deload week.
- **Weekly layout (Claude's call):**

| Day | Type | Focus |
|---|---|---|
| 1 | Lift | Full Body A |
| 2 | Body care | Hips and Low Back Mobility |
| 3 | Body care | Long Walk and Full-Body Stretch |
| 4 | Lift | Full Body B |
| 5 | Body care | Shoulders and Upper Back Opening |
| 6 | Body care | Long Walk and Full-Body Stretch |
| 7 | Body care | Nervous System Downshift |

  All 4 body-care routines are reused as-is from Build & Restore. The walk-and-stretch day appears twice, because a walk is the easiest thing to do while traveling.

- **Lifting days (Claude's call):** every lift comes from Build & Restore, so clients already know their weights. Home swaps stay the same.

| Full Body A | Sets | Full Body B | Sets |
|---|---|---|---|
| Barbell Hip Thrust | 3 | Romanian Deadlift | 3 |
| Leg Press | 3 | Bulgarian Split Squat | 2 |
| Lat Pulldown | 3 | Seated Cable Row | 3 |
| Seated Dumbbell Shoulder Press | 2 | Incline Dumbbell Press | 2 |
| Seated Leg Curl | 2 | Cable Lateral Raise | 2 |
| Cable Crunch | 2 | Pallof Press | 2 |

  This works out to about 5 to 6 hard sets per week for each priority muscle group, about half of Build & Restore. Each session runs about 35 to 40 minutes.

- **Effort cue, the same all 4 weeks:** "Use your Build & Restore weights. Stop with 2 reps left." This replaces the 6-week tier system for this block only.
- **Rachel Challenge Sets (Claude's call):** none. They push toward failure, and this block doesn't.
- **Carried over unchanged:** no access codes, the gym/home name swap, the 7-cell week strip, the daily walk section, no mini session, and no em dashes.

## Constraints

- Older blocks' HTML must stay byte-identical when the generator runs.
- Rachel approves the program content before anything is generated, the same gate as Build & Restore.
- Jeff pushes. Claude prepares the commit and stops.

## Left to the builder

- `WEEKS`, `DELOAD_WEEK`, `GOALS`, `INTROS` and `CUE_SUFFIX` are module globals sized for 6+1 weeks. Make the week count, the deload and the weekly copy settable per program without changing the old output.
- The goal box and intro copy for weeks 1 to 4, including a holiday-aware line in weeks 3 and 4 (Christmas and New Year weeks).
- Add the block's URLs to `access-codes/access_codes.md` (no codes).
