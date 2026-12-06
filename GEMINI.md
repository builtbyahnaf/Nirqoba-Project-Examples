# Repository Rules for Agents (`Nirqoba Example Projects`)

This file defines the repository-level rules for all AI coding agents working in this workspace. It complements [AGENTS.md](AGENTS.md) (which covers Nirqoba `0.995-prerelease` language syntax, stdlib/Win32 APIs, and compiler verification). Do not replace or merge this file into `AGENTS.md`.

---

## 1. Repository Purpose: Real-World Stress Test Catalog

This repository is a showcase catalog demonstrating what can be built with **Nirqoba**. Every project here doubles as a **real-world stress test** to evaluate whether the Nirqoba language, compiler, runtime, CDMM, and standard/Win32 libraries are ready for production-grade implementation.

---

## 2. Strict Folder Isolation

- **One folder per project:** Keep every file belonging to a project strictly inside its own respective title folder at the repository root.
  - Example: If a game is named `"Arcade Chess"`, all of its files (`Nirqoba.toml`, `src/`, `assets/`, `build/`, `README.md`, build scripts, etc.) must live inside `Arcade Chess/`.
- **No root clutter:** Never place project-specific source files, assets, temp artifacts, or build outputs in the repository root or across another project's directory.
- **Self-contained builds:** Each project must be buildable and runnable from within its own folder without relying on ad-hoc files outside it (other than documented shared Nirqoba SDK/stdlib paths).

---

## 3. Project Documentation & Formatting Rules

- **Mandatory `README.md`:** Every project folder must include a `README.md` containing:
  - A concise, accurate description of the project
  - Key features and mechanics
  - Build and run instructions (exact commands)
  - Controls or usage guide
- **No em dashes (U+2014) or en dashes (U+2013):** Strip all em dashes and en dashes from every `README.md`, project description, and documentation file. Use commas, colons, parentheses, semicolons, or standard ASCII hyphens (`-`) instead.
- **Truthful documentation:** Only document features, controls, and build steps that are actually implemented and verified in that project.

---

## 4. Quality & Craftsmanship Bar

Generic, cringe, sloppy, non-optimized, or visually unappealing projects are **not accepted**. Every project must meet a high engineering and presentation bar:

1. **Visual & Interactive Polish:**
   - Intentional color palettes, clean layout, readable HUD/UI, smooth animations, responsive input, and clear player/user feedback (particles, transitions, sound effects, or state indicators where appropriate).
   - No placeholder programmer-art rectangles unless stylized deliberately as part of a cohesive aesthetic.
2. **Performance & Optimization:**
   - Avoid per-frame heap allocations in hot loops; reuse buffers (`PixelBuffer`, `List<T>`) via `borrow ptr`.
   - Use delta-time frame pacing (`time.Timer`), appropriate numeric types, and clean algorithms.
   - Verify clean memory behavior (`nirqoba run --debug-enabled` or `--inspect-cdmm` where applicable).
3. **Clean Nirqoba Architecture:**
   - Follow all 20 core rules in [AGENTS.md](AGENTS.md) and consult [SYNTAX_GUIDELINES.md](SYNTAX_GUIDELINES.md) before guessing syntax.
   - Organize non-trivial projects into clean, focused modules under `src/` with proper `Result`/`Option`/`attempt` error handling.

---

## 5. Reporting Compiler & Language Obstacles

Because these projects stress-test Nirqoba in real-world scenarios, **always report compiler-side and language-side obstacles clearly** to the user while building:

- Include the exact `NRQxxxx` diagnostic code, compiler error/ICE message, or linker/runtime failure.
- Note the minimal reproduction pattern (what construct, generic, borrow, FFI, or stdlib call triggered it).
- Explain any workaround used (if one was possible) or clearly state if the issue is a hard blocker so the maintainer can fix it in the compiler/language in the background.
- Never silently hide compiler bugs or pretend a broken feature works.
