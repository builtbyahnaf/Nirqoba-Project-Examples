# HILL CLIMB

An arcade hill climb racer for the Windows console. One car, one endless hill, one
tank of fuel. Drawn as braille dots, eight per cell, coloured with 256 colour
indices on every element, sixty frames a second, and rebuilt from the window size
every frame so a resize is just a new view.

Written in Nirqoba (`0.991-prerelease`).

## Play

```
./hillclimb.exe
```

| key | action |
| --- | --- |
| RIGHT or D | accelerate (hold it) |
| LEFT or A | brake, then reverse |
| H | help and colour key |
| P | pause |
| R | restart the same hill |
| Q or ESC | quit |
| SPACE | start, restart, resume |

Coins are score. Green cans are fuel. Land on your head, roll past ninety degrees,
or run the tank dry while stopped and the run is over. Distance is the score, the
best distance is kept in `hillclimb.best` next to the executable.

Keys are edge triggered on this console, so gas and brake latch for 0.15 s per
press, which is what makes holding a key feel like holding a key.

## Build

```
./build.sh
```

The script checks, then builds. Two things about this toolchain are worth knowing,
because both are worked around inside it:

1. The compiler looks for its runtime as `nirqoba_runtime.lib` (note the spelling)
   in `build/msvc-release/lib`, while the SDK ships it spelled
   `nrqoba_runtime.lib` in `C:\Program Files\Nirqoba\lib`. The script stages the
   shipped file under the name the compiler wants.
2. The shipped runtime is older than the compiler and is missing two symbols the
   compiler now emits: `nrq_runtime_abi_v1_production` and `nrq_string_byte_at`.
   `tools/runtime_shim.c` supplies them, and the script links its object file with
   `--link-arg` when the first link attempt fails.

Build output goes to `hillclimb.exe` (and `build/link.log` when the first attempt
fails). Nothing else is generated.

## Shape of the code

| file | what lives there |
| --- | --- |
| `src/main.nrqba` | flags, help text, dispatch. Nothing else |
| `src/game.nrqba` | structs, physics, camera, world, HUD, scenes, session, headless modes |
| `src/palette.nrqba` | glyph code points, hues, and the ramps that map fuel and speed to colour |
| `src/canvas.nrqba` | the packed `uint32` cell buffer, primitives, and the escape encoder |
| `src/platform.nrqba` | the console, keys, the clock, argv flags, the best distance file |
| `src/track.nrqba` | the hill, as pure functions of seed and distance |

Struct types cannot cross module boundaries in this compiler, so every function
that owns or receives a `Game`, `Car` or `View` lives in `game.nrqba`. What crosses
a boundary is numbers, strings, enums and raw `uint32` or `byte` buffers.

The hill is not stored. It is five sine waves whose phases come from the seed, plus
a 13.5 percent rising grade, and the slope is the analytic derivative of that same
sum. Physics and renderer therefore cannot disagree about where the ground is, and
the track is infinite for free.

A frame is a `uint32` per cell (glyph in the high bits, hue in the low bits), run
length encoded into one escape sequence per run. That is what keeps a 164x50 frame
under 26 kilobytes of output instead of a few hundred.

## Dots

The world layer is braille, not text. Every cell is one code point in `U+2800` to
`U+28FF`, whose low eight bits are a two by four dot matrix, so the playfield is
twice as wide and four times as tall as its character grid: at ninety columns the
hill is solved on a 180 by 104 dot canvas, twelve dots to the metre, showing
fifteen metres of hill across the window with the car about a fifth of the width.

Text stays text. The HUD, the cards and the help screen are ordinary character
cells in the same buffer; a cell either holds a glyph or it holds dots, and the
renderer tells them apart by code point, which is why one buffer can carry both.

Depth is drawn with density and colour together: a solid graded sky, a hazy blue
far ridge, a sage near ridge, then solid brown dirt with a green grass cap on the
surface the car actually drives on. The car itself is a hand authored sixty four by
thirty two dot sprite, rotated by the car's own angle and sampled dot by dot, so it
shows its wheels, its windscreen and its driver at every window size instead of
turning into a blob when the view changes.

## Colour key

| element | hue | why |
| --- | --- | --- |
| sky | 27, 33, 39 | vivid blue, deepening towards the top of the window |
| clouds | 231 | white, drifting slower than the ground |
| far hills | 111, 153 | pale blue, aerial perspective: the further back, the paler |
| near hills | 108, 151, 65 | pale sage, paler below the crest, dark sage grain |
| grass | 154, 76, 70 | a lit blade edge over two greens |
| dirt | 172, 137, 94 | warm sand at the surface, through beige, to dark brown |
| car body | 196, 203, 88 | red, a salmon lit edge, a dark underside |
| windscreen | 51 | cyan, so the cabin reads against the red at a glance |
| wheels and hubs | 236, 255 | charcoal tyres, white hubs |
| rocks | 180 | pale, so a rock reads against the dirt |
| driver | 214, 226 | skin, then a bright helmet |
| coins | 220, 226 | gold ring, brighter centre |
| fuel cans | 34, 40 | green, with a lit top |
| fuel meter | 40 to 196 | green when full, amber at half, red at the end |
| speed readout | 40 to 226 | cool at a crawl, hot at full speed |
| danger text | 196 | the crash card and the warnings |
| smoke | 240, 231 | grey puffs, yellow sparks |

`--dump-hues` prints the same frame as raw colour indices, two hex digits per cell,
which is how the scheme is checked without a terminal to look at.

`build/frame_png.py` puts the three dumps back together into a PNG of the frame, so
the picture can be looked at on a machine that cannot run a VT console. It takes a
seed, a tick count, a window size, a scene and an optional crop:

```
python build/frame_png.py 3 620 164 50 --dump
python build/frame_png.py 7 300 90 26 --dump 20 30 112 78 6
```

`build/make_car.py` is where the car sprite is authored: it draws the machine,
prints it, and writes the string table that `draw_car` samples.

## Sizes

The view is rebuilt from the window every frame: the field of view widens on a wide
window, the HUD condenses on a narrow one, and the cards clamp themselves to what
fits. Checked at 56x16, 90x26 and 164x50.

## Headless modes

The game needs a real VT console, so redirected output has no pixel to paint. These
modes run the same code and print text instead:

```
./hillclimb.exe --selftest                 ten checks, exit code 0 on pass
./hillclimb.exe --trace                    physics trace at 60 Hz, full throttle
./hillclimb.exe --dump                     the live frame as plain text
./hillclimb.exe --dump-hues                the same frame as colour indices
./hillclimb.exe --dump-masks               the same frame as dot masks, hex per cell
./hillclimb.exe --dump-dots                one character per dot, for close reading
./hillclimb.exe --car-sheet                the car sprite alone, on an empty sheet
./hillclimb.exe --dump-title               the attract screen
./hillclimb.exe --dump-pause               the paused screen
./hillclimb.exe --dump-over                the crash card
./hillclimb.exe --dump-help                the help card
./hillclimb.exe --cols 100 --rows 30       window size for a dump
./hillclimb.exe --ticks 210                ticks to simulate before a dump
./hillclimb.exe --seed 7                   a specific hill
```

### Measured

`--selftest`, seed 7: all ten checks pass (drives forward, numbers stay finite,
fuel drains, deterministic replay, crash reachable, never sinks, layout follows the
window, every scene paints, escape framing, utf8 glyphs, terrain continuous).

Full throttle, no brake, 60 Hz, seed 7: 356.73 m in 900 ticks, 15.32 m/s top,
2.8 litres left in the tank. Seeds 3 and 11 track the same hill shape from
different phases, and land within a few metres either side.

A frame costs 3094 bytes at 56x16, 6148 at 80x24 and 25693 at 164x50, which at
sixty frames a second is still far below what the console will take.

The scene at three window sizes, rendered from the dumps:

`build/frame_56.png`, `build/frame_90.png`, `build/frame_164.png`

## Limits

The interactive path was not watched on a real console from this machine: every
check above is a headless one, plus the dumps and the rendered PNGs. Those prove
geometry, layout, colour indices and the shape of every element; they cannot prove
how the palette looks on glass, or how sixty frames a second feels in a terminal
that is being resized while the car is in the air.
