# TacoMan vs The Aliens

A 10-level browser game. Story and characters by Rishi Kallam, age 7.

TacoMan fights the aliens invading Earth by throwing tiny tacos. Rishi's friends Brush Hand, Long Tung, iPad Man, Letter Head, Nighe the Horsey and Radiohead join his squad along the way. Call one in for a few seconds by paying tacos.

## Play

Online: https://fossilbrainz-kp.github.io/tacoman/

Install it like an app, with its own icon and full screen, working offline after the first visit:

- **iPhone/iPad (Safari):** Share button → Add to Home Screen.
- **Android (Chrome):** menu ⋮ → Install app (or Add to Home screen).
- **Computer (Chrome/Edge):** the install icon at the right of the address bar.

Or open `index.html` in any browser. The game itself is that one file; `manifest.webmanifest`, `sw.js` and `icons/` make it installable.

## Controls

| Action | Keyboard | Phone/tablet |
|---|---|---|
| Move | Arrow keys or A/D | ◀ ▶ |
| Jump (press twice for a double jump) | Space, W or Up | JUMP |
| Throw tacos (hold) | X, J or Z | TACO |
| Call a helper / use their power | C or K | HELP / POWER |
| Close the helper picker | Esc | Tap outside |
| Sound on/off | M | ♪ |
| Level map | Esc | ☰ |

## Levels

1. Taco Town
2. Slime Street (Brush Hand joins)
3. Jiggly Jungle (Long Tung joins)
4. Salsa River (surf)
5. Block Mines (iPad Man joins, boss: Mother Sludge)
6. Alphabet Sky (Letter Head joins)
7. Night City (Nighe joins)
8. Space Surf (Radiohead joins)
9. The Mothership
10. The Alien King (final boss)

## Secrets

- One golden crayon is hidden in each of levels 1–9. Each gives +1 life, and finding all 9 unlocks Golden TacoMan, whose tacos do double damage.
- Invisible bonus blocks drop hearts or tacos when you jump into them from below.
- Type `RISHI` on the title screen, or tap TacoMan 5 times, for Rishi Mode.

## Tests

The scripts in `tests/` need Python 3 and Playwright (`pip install playwright && playwright install chromium`).

- `python3 tests/bot_playtest.py 0 1 2` runs a bot through the given levels (0-based) and reports whether it won and how many lives it used.
- `python3 tests/helpers_test.py` checks calling, paying for and dismissing helpers.

Progress is saved in the browser's local storage under `tacoman-v2`.
