# Retrospective

## Together

**What worked well**
- Splitting by domain: each member worked mostly in their own files, which
  limited conflicts.
- Robustness: no broken case tested (config, highscores, missing images,
  generator, random keys) produces a traceback.
- The cheat mode, which saved a lot of time to test the last levels, and
  which the reviewer will use.

**What we would do differently**
- Test the packaging in the first week, as planned: path, double-click and
  highscore problems only show up once packaged.
- Create a branch before each large change, to avoid conflicts on `main`.
- Write automatic tests (pytest) along the way, instead of manual tests and
  throwaway scripts.
- Write more code ourselves instead of handing it to the AI: we learned the
  most on the parts we wrote alone.

## mben-mer

- **Worked well**: the BFS and the ghost structure (one more behaviour only
  costs a small subclass), the robustness of the configuration, and the first
  packaging test, which found a real bug before submission.
- **Would do differently**: extract a class dedicated to the maze (grid,
  free-cell search, BFS); today this code is spread between `Level` and
  `Ghost`, with a duplicate.

## badekeul

- **Worked well**: the rendering layer (once `Image` and `Screen` were in
  place, every screen, the HUD and the text were built on top of them without
  touching forbidden functions), and the background images made on imposed
  coordinates, which let the code write exactly inside the frames.
- **Would do differently**: start the packaging earlier, and write the
  automatic tests at the same time as the code.
