# Slide Deck Builder (Claude Code skill)

A Claude Code skill that builds Google Slides presentations in a bold, high-contrast
"big statement, then proof" style: one punchy idea per slide, a single accent color,
one clean font, and a steady statement → proof → statement → proof rhythm. Great for
webinars, talks, and pitch decks.

It was built around one brand (green accent, Poppins font, a logo in the corner). Swap
those for your own and it becomes your deck builder.

## What's in here

- `slide-deck-builder/SKILL.md` — the design system and the rules Claude follows: colors,
  type sizes, the nine slide layouts, the flow pattern, and the image-generation prompts.
- `slide-deck-builder/build_example.py` — a runnable example that builds a 6-slide deck
  (title, hero statement, headline, milestone stat, bullet list, call-to-action) through
  Google's Slides API, so you can see the system in action.

## Install it

Drop the `slide-deck-builder` folder into your Claude Code skills folder:

```bash
cp -R slide-deck-builder ~/.claude/skills/
```

That's it. Next time you start Claude Code, ask it to "build a slide deck" and it'll use
this skill.

## Make it yours

Open `slide-deck-builder/SKILL.md` and change:

- **Colors** — replace the green accent (`#00c853`) with your brand color.
- **Font** — swap Poppins for your font.
- **Logo** — in `build_example.py`, replace `LOGO_BLACK` / `LOGO_WHITE` with your own logo
  image links, and set `PRES_ID` to a Google Slides deck you've created.

## Note

The example script uses the Google Workspace command-line tool (`gws`) to talk to Google
Slides. If you don't have that set up, you can still use the design system in `SKILL.md`
to guide any deck you build by hand or with another tool — that's where the real value is.
