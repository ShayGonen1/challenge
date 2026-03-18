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

### `.agents/skills/presentation-builder/`
A reusable skill definition (`SKILL.md`) for generating PPTX decks from structured briefs. Installed via `skills-lock.json` from `supercent-io/skills-template`.
