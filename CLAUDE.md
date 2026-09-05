# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

```bash
# Install dependencies
npm install

# Run the presentation generator
node create_presentation.mjs

# Run the physics simulation
python radial_force.py
```

## Project Structure

This workspace contains two independent scripts:

### `create_presentation.mjs` — PPTX Generator
An ES module (Node.js) that builds a 6-slide Hebrew-language PowerPoint presentation on the topic "שגרה בעת מלחמה" (Routine During Wartime). It uses two libraries:
- **pptxgenjs** — builds slides declaratively (shapes, text, images, transitions)
- **jszip** — post-processes the saved `.pptx` file to inject OOXML `<p:timing>` animation blocks (fade-in per element) that pptxgenjs does not natively support

Output: `שגרה_בעת_מלחמה.pptx` in the project root.

The post-processing step reads shape IDs from the generated slide XML using regex, skips a configurable number of background shapes per slide (`skipMap`), and injects click-triggered fade animations for the remaining elements.

### `radial_force.py` — Physics Simulation
A CLI tool that solves a 2D point-mass problem under a constant-magnitude radial force **F = −F₀r̂**. Initial position is always `R x̂`. Supports four sections:
1. Analytical: time until first stop (released from rest)
2. Analytical: circular-orbit speed `√(F₀R/m)`
3. Analytical: time-difference between the two motions reaching `−R x̂`
4. Numerical: Euler integration (N=10000) with trajectory plot via matplotlib

### `real_or_ai.html` — "Real or AI?" Game
A single-file, dependency-free mobile web game (open it in a browser — no build step, no
network). The player sees one picture at a time and has to call it as a real photo or an
AI generation, by swiping the card (left = AI, right = real) or tapping the buttons.

Every picture is drawn at runtime on a `<canvas>` by a seeded PRNG (`mulberry32`), so the
game ships no image assets. Five scene painters live in `SCENES` — landscape, city,
portrait, food, interior. Each is called as `scene(g,w,h,R,ai,sub)` and returns
`{tell, focus}`:
- when `ai` is false the scene is rendered clean;
- when `ai` is true one authentic generative-AI artifact is injected (six fingers,
  gibberish signage, a reflection that doesn't match the ridgeline, two suns, conflicting
  shadows, melting window grids, a plate rim that never closes, …);
- `tell` is the artifact key looked up in `I18N[lang].tells`, and `focus` is the
  normalised spot the reveal ring circles so the player learns the tell;
- `sub` (0..1) rises with the level and shrinks/fades the artifact.

Features: 3 lives, per-round timer with speed bonus, streak multiplier, difficulty ramp,
2.1× zoom-and-pan inspector, WebAudio blips, haptics, `localStorage` best score, and an
English/Hebrew (RTL) toggle.

To add a scene: write a painter with the same signature, push it into `SCENES`, and add
its artifact keys to the `tells` map in both languages.

### `.agents/skills/presentation-builder/`
A reusable skill definition (`SKILL.md`) for generating PPTX decks from structured briefs. Installed via `skills-lock.json` from `supercent-io/skills-template`.
