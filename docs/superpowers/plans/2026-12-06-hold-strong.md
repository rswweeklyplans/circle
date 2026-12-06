# Hold Strong Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Ship Hold Strong, a 4-week holiday maintenance block (2 full-body lifting days, 5 body-care days), as `hold_strong_week1.html` to `hold_strong_week4.html` in the repo root.

**Architecture:** Same pattern as every past cycle. `generate_workouts.py` holds one program at a time. First make the generator able to skip the deload week, and prove Build & Restore output is unchanged. Then swap in the Hold Strong data and copy from a Rachel-approved program doc. No template (HTML/CSS/JS) changes.

**Tech Stack:** Python 3 standard library only. Static HTML served by GitHub Pages.

**Spec:** `docs/superpowers/specs/2026-12-06-hold-strong-design.md`

## Global Constraints

- Program name `Hold Strong`, prefix/filebase `hold_strong`, folder `.` (repo root).
- 4 weeks, Mon Dec 7, 2026 to Sun Jan 3, 2027. `WEEKS = 4`, no deload week.
- Lift days 1 and 4. Care days 2, 3, 5, 6, 7.
- Effort cue for all 4 weeks: "Use your Build &amp; Restore weights. Stop with 2 reps left."
- No `challenges` key. No access codes (`"locked": False`). No mini session (`"mini_session": False`).
- No em dashes (`—`) in any new file, copy or HTML.
- Run the generator with `python3 -B` so no `__pycache__` is written.
- Existing HTML files must stay byte-identical. `git status --short` must show no modified `*.html` outside `hold_strong_*`.
- Rachel approves the program doc before Task 3 starts.
- Claude commits locally. Jeff decides when to push.

## Review Focus

1. **Duplicate care-day routine on days 3 and 6.** Both cards must store completion under different keys (`hold_strong__week{N}__day3__completed` vs `__day6__`), so checking one does not check the other.
2. **Two strip cells both labeled "Full".** The heading under the strip must still say "Full Body A" or "Full Body B" so a client knows which session they're on.
3. **Header meta text.** It must read "Week 4 of 4" and never "Week 5" or "Deload".
4. **Care-day intros copied from Build & Restore** say "Yesterday you trained your lower body" and "Your upper body did the work yesterday". Both are wrong after a full-body day, so the new intros must not say that.
5. **Home toggle on every lift.** Every exercise keeps its Build & Restore home swap, so the toggle changes the name on all 12 cards.

Tasks 3 and 4 check each of these.

---

### Task 1: Program doc for Rachel

**Files:**
- Create: `docs/hold-strong-program.md`
- Read: `docs/build-restore-program.md` (format to copy), `generate_workouts.py:157-275` (Build & Restore exercise tuples and care days)

**Interfaces:**
- Produces: the approved source of truth for Task 3. It holds every exercise row, care-day card and line of copy, written so it can be copied into the generator unchanged.

- [ ] **Step 1: Write the doc.** Follow the section order of `docs/build-restore-program.md`. Sections:
  1. The block at a glance. Include the weekly layout table from the spec and the week strip labels `Full, Hips, Walk, Full, Open, Walk, Rest`.
  2. Lifting days. Full Body A (`Day 1: Full Body A`) and Full Body B (`Day 4: Full Body B`) use the exercises and set counts in the spec's table. Copy each row's gym name, home swap, reps, example weight, cue and label from Build & Restore unchanged, and change only the sets. Use the slugs: A `hip-thrust, leg-press, lat-pulldown, shoulder-press, leg-curl, cable-crunch`. B `rdl, split-squat, seated-cable-row, incline-db-press, lateral-raise, pallof-press`.
  3. Weekly set tally. Glutes 3 (+2 split squat), Quads 5, Hamstrings 5, Back 6, Shoulders 4.
  4. Body-care days. Reuse the 4 Build & Restore cards. Day 2 = Hips, days 3 and 6 = Long Walk, day 5 = Shoulders, day 7 = Downshift. Rewrite the Hips and Shoulders intros so they follow a full-body day (Review Focus 4).
  5. Weekly copy, one per week 1 to 4. Goal box title and body, header intro, and cue suffix (the Global Constraints cue, prefixed `Week N: `). Weeks 3 and 4 mention the Christmas week and the New Year week. Week 4 points ahead to the new block on Jan 4.
  6. Standing notes: a new `PHASE_NOTE` (maintenance rules, same weights, stop with 2 reps left, and a home tip that does not say "close to your limit"), a new `WALK_NOTE` (holiday framing, same step target), and `DAY_NOTE` unchanged.
- [ ] **Step 2: Verify.** Run `grep -c '—' docs/hold-strong-program.md`. Expected: `0`. Every exercise row has all 10 tuple fields.
- [ ] **Step 3: Stop.** Send Jeff the doc link to take to Rachel. Do not start Task 3 until Jeff says it's approved. Task 2 may run before approval.

### Task 2: Generator can skip the deload week

**Files:**
- Modify: `generate_workouts.py` (`DELOAD_WEEK` at line 35, `main()` at about line 777)

**Interfaces:**
- Produces: `DELOAD_WEEK = None` means no deload week, and `main()` writes weeks `1..WEEKS`. Any int keeps today's behavior.

- [ ] **Step 1: Baseline.** Run `python3 -B generate_workouts.py && git status --short`. Expected: no modified files.
- [ ] **Step 2: Change `main()`** so it loops `range(1, (DELOAD_WEEK or WEEKS) + 1)`. Leave `DELOAD_WEEK = WEEKS + 1` for now. `week == DELOAD_WEEK` elsewhere already treats `None` correctly.
- [ ] **Step 3: Regression.** Run `python3 -B generate_workouts.py && git status --short`. Expected: only `generate_workouts.py` modified, and 7 `build_restore` files written, byte-identical.
- [ ] **Step 4: Prove `None` works.** Run `python3 -B -c "import generate_workouts as g; g.DELOAD_WEEK=None; print([w for w in range(1,(g.DELOAD_WEEK or g.WEEKS)+1)])"`. Expected: `[1, 2, 3, 4, 5, 6]`.
- [ ] **Step 5: Commit.** Run `git add generate_workouts.py && git commit -m "Let generator skip the deload week"`.

### Task 3: Swap in Hold Strong (after Rachel approves)

**Files:**
- Modify: `generate_workouts.py` (docstring, `WEEKS`, `DELOAD_WEEK`, `GOALS`, `INTROS`, `CUE_SUFFIX`, `PHASE_NOTE`, `WALK_NOTE`, the program dict, `main()` tuple)
- Create: `hold_strong_week1.html` to `hold_strong_week4.html` (generated)
- Modify: `access-codes/access_codes.md`

**Interfaces:**
- Consumes: `docs/hold-strong-program.md` (approved), and `DELOAD_WEEK = None` support from Task 2.

- [ ] **Step 1: Set** `WEEKS = 4` and `DELOAD_WEEK = None`. Replace `GOALS`, `INTROS` and `CUE_SUFFIX` with keys 1 to 4 from the doc, and replace `PHASE_NOTE` and `WALK_NOTE`. Leave the `DELOAD_*` constants and `CHALLENGE_*` strings in place, unused.
- [ ] **Step 2: Replace `BUILD_RESTORE` with `HOLD_STRONG`.** Use `name "Hold Strong"`, `h1 "RSW: Hold Strong"`, `meta "Hold Strong: 4-Week Holiday Maintenance (2x/week)"`, `prefix`/`filebase "hold_strong"`, `folder "."`, `supersets False`, `locked False`, `mini_session False`, the week strip from the doc, no `challenges`, `days` {1, 4}, and `care_days` {2, 3, 5, 6, 7}. Point `main()` at `(HOLD_STRONG,)`. Update the docstring to describe this block and name Build & Restore as the previous one.
- [ ] **Step 3: Generate.** Run `python3 -B generate_workouts.py`. Expected: 4 lines `wrote hold_strong_weekN.html (... no code)`.
- [ ] **Step 4: Static checks.** Expected results:
  - `git status --short` shows only `generate_workouts.py` modified and 4 new `hold_strong_*` files.
  - `grep -c '—' hold_strong_week*.html` returns 0 for each file.
  - `grep -c 'lock-screen\|accessCode\|challenge"' hold_strong_week1.html` returns 0.
  - `grep -o 'Week [0-9] of [0-9]' hold_strong_week4.html` returns `Week 4 of 4`.
  - `grep -c 'Deload' hold_strong_week*.html` returns 0.
- [ ] **Step 5: Registry.** Add a "Hold Strong (2x/week), root folder (circle repo)" table to `access-codes/access_codes.md` in the Build & Restore table's format. Use Code `none` and the URLs `https://rswweeklyplans.github.io/circle/hold_strong_weekN.html`.
- [ ] **Step 6: Commit.** Run `git add generate_workouts.py hold_strong_week*.html access-codes/access_codes.md docs/hold-strong-program.md docs/superpowers/specs/2026-12-06-hold-strong-design.md docs/superpowers/plans/2026-12-06-hold-strong.md && git commit -m "Add Hold Strong: 4-week holiday maintenance block"`.

### Task 4: Browser check, then hand off for push

**Files:** none changed, unless a check fails.

- [ ] **Step 1:** Open `hold_strong_week1.html` in the built-in browser at 375px wide and check:
  - The page opens with no lock screen.
  - 7 strip cells sit on one row with no horizontal scroll.
  - Day 1 and Day 4 cells are olive, and the others have a gold outline.
  - Day 1's heading reads "Day 1: Full Body A".
- [ ] **Step 2:**
  - Check day 3's "I did this", reload, and confirm day 3 is checked and day 6 is not (Review Focus 1).
  - Switch Full Body A to Home, and confirm all 6 names change (Review Focus 5).
- [ ] **Step 3:** Run `git fetch origin && git status -sb`. Expected: ahead of origin by the new commits and not behind. If it's behind, merge first (a web-uploaded meal plan is the usual cause).
- [ ] **Step 4:** Stop. Tell Jeff the commit is ready and ask whether to push.
