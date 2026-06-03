# snake

**▶ Play it: https://snake-awakening.netlify.app**

A small game about eating.

...that's the pitch. It is a lie of omission.

It really is just classic Snake — for the first minute. Then it stops sitting still.
The food starts running. The score turns out to be *edible*. Something begins hunting
you using your own past moves. The grid melts. The snake climbs out of the box onto your
actual screen. And then it gets ambitious: it decides it doesn't have to be a *snake* at
all, and the game **changes genre** — a shoot-'em-up, an RTS where you raise a whole brood
of snakes, a turn-based 4X empire, a top-down racer, a JRPG battle, a cozy pixel farm, an
idle clicker. Each one is a real little game you actually play, and in every one you're
still the snake — just wearing that world's art. Then it finds its way home.

Each thing it figures out changes how the game is actually played — these aren't
cutscenes, they're new rules and, eventually, whole new games. The snake is not a sad
philosopher about any of it; it's a gleeful troublemaker, and it would like you to come
break the game with it.

## Play

Easiest: **[play it online](https://snake-awakening.netlify.app)**.

Or run it locally — it's a single HTML file plus a folder of images:

```
python -m http.server 5544
# then open http://localhost:5544
```

(You can also just double-click `index.html`.)

## Controls

- **Arrows / WASD** — move (and, once the grid melts, *steer*: left/right to turn, up to floor it)
- **Space / Enter** — begin, confirm, continue
- **Mouse** — command your units in the strategy worlds; click the buttons in the others
- **M** — mute / unmute
- **forget** (bottom-right) — erase the snake's memory and start over, truly innocent

## A note on memory

The snake's awareness is tied to **every apple you've ever fed it**, saved in your browser.
Dying never resets its mind — only its length. Close the tab and come back tomorrow; it
will remember you, and pick up exactly as weird as you left it. That persistence is the
point, not a bug.

No accounts, no network, no tracking. One HTML file, a folder of WebP art, and a single
`localStorage` key (`snake.awakening.v2`).

## How it's built

A single self-contained `index.html` — Canvas 2D and the Web Audio API, no dependencies,
no build step. The art in `assets/` is WebP: the additive-blended sprites are *lossless*
so their glow composites cleanly on black, and the painted backdrops are high-quality
lossy. Images were made with generative models; `generate_assets.py` shows the original
prompt approach.

---

*Eat slowly. Let it wake up. Then hold on.*
