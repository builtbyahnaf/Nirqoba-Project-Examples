# Neon Pinball

A native Windows 2D synthwave arcade pinball game built in Nirqoba `0.995-prerelease` using `lib/win32` and `lib/std`. It compiles directly to native x64 machine code with deterministic CDMM memory cleanup, zero per-frame heap allocations in the hot loop, sub-stepped rigid-body physics, alpha-blended procedural graphics, and synthesized PCM WAV sound effects.

## Features and Mechanics

- **Sub-stepped 2D Pinball Physics (8x per frame):** Continuous circle-vs-capsule collision against a 16-segment curved upper arch, plunger lane, one-way launch gate, guide rails, active slingshots, and articulated flippers.
- **True Lever-Arm Flipper Kinematics:** Dual articulated flippers transfer real angular velocity based on contact distance from the pivot, allowing aimed shots up the center, left drop-target bank, or top rollover lanes.
- **Spring Plunger and One-Way Gate:** Hold `Space` or `Down` to compress the glowing coil spring and release to launch. Once the ball exits the lane, the top gate closes automatically.
- **Playfield Targets and Scoring:**
  - **3 High-Voltage Pop Bumpers:** Cyan, magenta, and gold bumpers with hit recoil, shockwave rings, spark bursts, combo escalation, and screen shake.
  - **2 Active Slingshots:** Diagonal kickers above the flippers with electric flash animations.
  - **3 Top Rollover Lanes (N-R-Q):** Lighting all three increments the score multiplier (up to `5X`) and awards a lane bonus.
  - **4 Left Drop Targets:** Completing all four triggers **Hyper Mode** (double effective multiplier and glowing table border pulse for 10 seconds) plus a 2,500-point bonus.
  - **Table Nudge:** Tap `W` or `Up` to nudge the table with a built-in cooldown.
- **Procedural 2D Graphics and Hardware Audio:**
  - Pre-baked static playfield and right-hand Arcade Backglass HUD (`780x760` framebuffer) with aspect-ratio-preserving GDI `StretchDIBits` scaling and flicker-free letterboxing/pillarboxing on window resize and maximize.
  - Pre-baked radial neon glow sprites and 3D-shaded chrome pinball sprite composited via `PixelBuffer.blit_alpha`.
  - Custom zero-allocation 5x7 arcade bitmap font renderer.
  - Pure-Nirqoba 16-bit 22050 Hz PCM `.wav` synthesizer (`src/sfx.nrqba`) that generates 7 arcade sound effects into `assets/` on first run and plays them via `winmm.dll` (`audio.play_sound`).
  - Persistent high score stored in `highscore.txt`.
  - Live `FPS` and physics telemetry readout on the HUD.

## Project Structure

- `Nirqoba.toml`: Project manifest depending on `lib/win32` (`user32`, `kernel32`, `gdi32`, `winmm`).
- `src/main.nrqba`: Win32 window creation, asset baking, high score persistence, input polling, and delta-time game loop.
- `src/game.nrqba`: Pinball table state, 8x sub-stepped physics solver, fixed-capacity particle/ring/trail pools, and dynamic frame renderer.
- `src/canvas.nrqba`: CDMM-owned 32-bit ARGB framebuffer with aspect-ratio-preserving `StretchDIBits` presentation and margin clearing for resize and maximized windows.
- `src/gfx.nrqba`: 2D drawing primitives, tapered capsule renderer, alpha-blended rings, pre-baked table background, glow sprites, and chrome ball sprite.
- `src/font.nrqba`: Zero-allocation 5x7 bitmap pixel font and padded numeric HUD formatter.
- `src/sfx.nrqba`: Procedural 16-bit PCM WAV generator and `audio.play_sound` wrappers.

## Build and Run

Run from inside the `Neon Pinball` folder:

```powershell
nirqoba check
nirqoba build -O2 -o neon_pinball.exe
.\neon_pinball.exe
```

## Controls

- **Left Flipper:** `A`, `Left Arrow`, or `Z`
- **Right Flipper:** `D`, `Right Arrow`, or `M`
- **Launch Ball (Plunger):** Hold and release `Space` or `Down Arrow`
- **Nudge Table:** `W` or `Up Arrow`
- **Start / Restart:** `Enter`, `Space` (on title screen), or `R`
- **Quit:** `Esc`
