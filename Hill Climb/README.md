# HILL CLIMB

A native Windows 2D hill climb racer. One buggy, one endless hill, one tank of
fuel, drawn as real pixels into a fixed frame and presented through GDI, so the
car keeps its wheels, its windscreen and its shape at every window size.

Written in Nirqoba `0.995-prerelease` with `lib/win32` (user32, gdi32, kernel32).

## Play

```
./hillclimb.exe
```

| key | action |
| --- | --- |
| RIGHT or D | accelerate (hold it) |
| LEFT or A | brake, then reverse |
| H | help card |
| P | pause |
| R | restart the same hill |
| ENTER or SPACE | start, resume, restart |
| Q or ESC | quit |

Coins are score. Green cans refill the tank. Land on your head, roll past ninety
degrees, or run the tank dry while stopped and the run is over. Distance is the
score; the best is kept in `hillclimb.best` beside the executable.

## Build

```
./build.sh
```

The script checks the project, then builds the manifest in `Nirqoba.toml`, which
depends on `C:/Program Files/Nirqoba/lib/win32`. Output is `hillclimb.exe`.

## How the picture is made

The game draws into one 960 by 540 framebuffer, one pixel per pixel, and the
window only ever scales that finished picture. `canvas.present_scaled` keeps the
aspect ratio and fills the spare edges with black bars, so a resized or maximised
window shows the same scene, just larger: nothing in the car, the HUD or the
lettering is ever resampled from a different size.

* Sky: a two stop vertical gradient, a soft sun and drifting two tone clouds.
* Depth: a far ridge and a near ridge, each with parallax, a lighter crest and a
  darker base. Colour does the aerial perspective, not dithering.
* Ground: one vertical fill per screen column, sampled from the hill functions,
  so the surface is continuous at every pixel. Grass cap, a dark topsoil line,
  two wavy dirt strata and a scatter of pebbles.
* Car: the body is a handful of rounded solids in the car's own metres, baked
  once at startup into an antialiased 160 by 88 sprite and sampled through the
  chassis angle. The wheels are drawn at runtime as real circles with rims,
  spokes and hubs at a fixed radius, so they stay round and keep spinning while
  the body tilts.
* Interface: a rounded translucent panel set, a fuel bar that turns amber then
  red, and a speed gauge with a needle. All lettering is a hand packed 5 by 7
  bitmap alphabet, drawn at integer scales.

## Shape of the code

| file | what lives there |
| --- | --- |
| `src/main.nrqba` | flags, help text, dispatch. Nothing else |
| `src/game.nrqba` | structs, physics, camera, sprite bake, world, HUD, scenes, window loop, headless modes |
| `src/track.nrqba` | the hill, as pure functions of seed and distance |
| `src/canvas.nrqba` | the framebuffer, its primitives and the aspect correct GDI presentation |
| `src/paint.nrqba` | every colour, as one packed ARGB constant |
| `src/font.nrqba` | the 5 by 7 alphabet and text helpers |
| `src/image.nrqba` | writes a frame out as a PPM screenshot |

The hill is not stored. It is five sine waves whose phases come from the seed,
plus a 13.5 percent rising grade, and the slope is the analytic derivative of the
same sum, so physics and renderer cannot disagree about where the ground is and
the track is infinite for free.

The physics is a sprung chassis with two contact points, gravity, drive, brake,
rolling resistance and a friction clamp scaled by the normal force. It runs at a
fixed 120 Hz step fed by an accumulator, so it behaves the same on a fast machine
and a slow one.

## Headless modes

The window needs a desktop, so these run the same code and write text or a file:

```
./hillclimb.exe --selftest                 ten checks, exit code 0 on pass
./hillclimb.exe --trace --seconds 8        distance and speed every second
./hillclimb.exe --shot build/shot.ppm --scene play --ticks 260
./hillclimb.exe --scene title|play|pause|over|help
./hillclimb.exe --seed 7
```

`build/ppm_png.py` turns a screenshot into a PNG, and can crop and magnify:

```
python build/ppm_png.py build/shot.ppm build/shot.png 1
python build/ppm_png.py build/shot.ppm build/car.png 4 190 290 430 400
```

## Measured

`--selftest`, seed 7: all ten checks pass (starts on the hill, drives forward,
the tank drains, the numbers stay finite, the seed replays the same run, a rolled
car ends the run, the car never sinks, a coin is collected, every scene paints,
the camera follows).

Full throttle, seed 7: 146 metres and a 15.05 metre per second top speed after
twelve seconds, still rolling, on a track that keeps climbing.

The frames in `build/` are the rendered evidence: `shot_play.png`,
`shot_title.png`, `shot_pause.png`, `shot_over.png`, `shot_help.png` and the close
up `car_zoom.png`.

## Limits

The interactive window was opened once to prove it starts, but the play feel was
not watched frame by frame from here: every picture check above comes from the
same renderer through `--shot`. Those frames prove geometry, colour and layout;
they cannot prove how the handling feels at sixty frames a second in a resized
window.
