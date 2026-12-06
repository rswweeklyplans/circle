---
name: weekly-meal-plan
description: Build, publish, and caption the weekly Rachel Stephens Wellness meal plan (YYYY-MM-DD.html in the circle repo). Use when asked for this week's meal plan, a themed or holiday meal plan, or when the Sunday scheduled task runs.
---

# Weekly Meal Plan

Produces one file, `YYYY-MM-DD.html` in the repo root, live at
`https://rswweeklyplans.github.io/circle/YYYY-MM-DD.html`, plus a paste-ready Instagram caption.

## 1. Pick the date and theme

- File date = the Sunday the plan is built (today if today is Sunday, else the coming Sunday). Format `YYYY-MM-DD`; pretty date like `Dec 13, 2026`.
- If that file already exists, stop and report it. Do not overwrite.
- Theme: if the request names a theme or occasion (for example "holiday"), use it and log it as `special`. Otherwise read `meal-plan-themes.md` and take the cycle theme after the last `cycle` row. Special rows never advance the cycle.
- Seasonal awareness: the week containing Thanksgiving or Christmas (Dec 20 to 26) should be a `special` holiday week unless told otherwise.

## 2. Write the plan JSON

Write to a scratch file (not in the repo), shape:

```json
{"week_start_iso": "2026-12-13", "pretty_date": "Dec 13, 2026", "nutrition_focus": "Anti-Inflammatory",
 "breakfasts": [{"name": "...", "ingredients": ["US measures"], "steps": ["3 to 6 short steps"]}],
 "lunches": [], "dinners": [], "snacks": []}
```

Rules:
- Exactly 7 each of breakfasts, lunches, dinners, snacks. 28 unique names.
- Every recipe doable in about 40 minutes or less (the page intro promises this). No overnight bakes unless the active time is short and the step says so.
- Whole-food, home-cook friendly, functional medicine leaning: real protein at every meal, vegetables, healthy fats, minimal added sugar, seasonal produce.
- Each recipe must clearly serve the week's theme.
- No em dashes or en dashes anywhere. Use commas, periods, or colons.
- No recipe name reused from the last 4 plans (the render script enforces this).

## 3. Render and verify

```bash
python3 render_meal_plan.py /path/to/plan.json
```

It validates counts, steps, dashes, and repeats, then writes the HTML. Fix the JSON and rerun until it prints `OK`. Never edit the HTML by hand. Never modify `generate_meal_plan.py`.

## 4. Log and publish

1. Append a row to the History table in `meal-plan-themes.md`: `| YYYY-MM-DD | Theme | cycle or special |`.
2. `git pull --no-rebase --no-edit origin main` (the account rswweeklyplans sometimes uploads files through the web UI).
3. Commit only the new HTML and the theme log: `Add meal plan for week of <Mon D, YYYY> (<Theme>)`.
4. `git push origin main`. GitHub Pages publishes in about a minute.
5. Poll the live URL with curl (every 15 s, up to 3 minutes) until it returns 200 and the `<title>` is `Week of <pretty date> -- Weekly Meal Plan`. If curl cannot connect at all (status `000` or `CONNECT tunnel failed`), the cloud sandbox is blocking github.io: do not retry, report "live check skipped, network blocked", and treat a successful push as done.

If the push is rejected, do not force push. Push to a branch named `meal-plan-YYYY-MM-DD` instead and report it.

## 5. Caption

End the final message with the live URL, the theme, and this caption (it is NOT saved in the repo):

- First line: `Quick Wellness Reminders for this week 🌿`
- 5 to 6 short paragraphs. Each opens with a punchy imperative or claim as a plain sentence, then 2 to 3 sentences of plain-spoken functional medicine reasoning tied to the theme. Practical, specific, slightly contrarian.
- Closing paragraph ties the theme to whole-body outcomes (mood, hormones, immunity, energy) and ends with `pay attention to what changes. 🌿`
- No bold, numbers, bullets, hashtags, CTA, link mention, recipe highlights, or em dashes. No emoji except the two 🌿.
