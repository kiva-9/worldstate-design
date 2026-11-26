# Motion / Temporal Choreography & Animation

**Do not animate everything—animate only what meaningfully changes.**

This branch covers UI micro-feedback, web/app state transitions, presentation builds, motion graphics, title sequences, explainer videos, and programmatic animation. Pair with the [Temporal Pattern Library](../../patterns/temporal-patterns.md). Every composition must work when paused at rest; motion exists to reveal information, preserve spatial continuity, confirm input, or shape pacing—never merely to fill seconds.

## 1. Motion Direction Protocol

1. **Name the change:** Identify what the viewer needs to understand—entrance, exit, split, connection, focus shift, state toggle, true progression, or uncertainty. Describe each motion's purpose in one sentence; if you cannot, remove it.
2. **Design keyframes first:** Establish start and end static states, primary action, stationary elements, and visual anchors before interpolating paths. Preserve identity cues (ID, color, anchor position, or shape) across states unless intentionally staging a break.
3. **Layer attention:** Separate primary motion (story or user trigger), secondary motion (supporting context), and ambient motion (optional atmosphere). Keep one focal protagonist at any instant and leave the ambient layer static unless needed.
4. **Build a cue sheet:** Map start time, trigger, peak motion, settle time, reading hold, and exit. Separate narrative duration from transition speed—when a beat feels rushed, trim words rather than whipping text past unreadable speeds.
5. **Implement for the medium:** Interactive UI motion is an interruptible state machine; linear video is a deterministic function of time `f(t)`. Never force linear video timelines onto interactive controls.
6. **Review rendered frames:** Check keyframes, full playback, interruption stress, or deterministic frame exports; tune actual reading time, rhythm, collisions, and momentum rather than tweaking easing curves alone.

## 2. Motion Grammar & Timing Tokens

Use these ranges as calibrated starting points scaled by travel distance, copy length, frame rate, input modality, and tone—never let near-field button feedback wait a full second, and never cram a complex explanation into one second. Web/UI surfaces may adopt the optional [motion-tokens.css](../../assets/motion-tokens.css) stylesheet (`--ws-motion-*` custom properties and `@media (prefers-reduced-motion: reduce)` hooks; CSS tokens alone do not cover JS state interruption, cleanup, or pause controls).

| Tier | Starting Range | Typical Use |
|---|---|---|
| Instant | `0-100ms` | Focus rings, selection ticks, instant state swaps |
| Feedback | `120-220ms` | Buttons, toggles, active pills, compact popovers |
| State | `180-350ms` | Drawers, panels, local state shifts, list reorders |
| Scene | `300-700ms` | Shared-element transitions, scene shifts, seam reveals |
| Narrative | `0.6-2s+` | Single explanatory beat, path trace, structural morph |
| Hold | Content-driven | Reading completion, comprehension pause, visual rest |

- Start entrances on decelerating curves such as `cubic-bezier(.16,1,.3,1)`, exits on accelerating curves like `cubic-bezier(.4,0,1,1)`, and symmetric shifts on `cubic-bezier(.4,0,.2,1)`. Transform and color changes need not share identical durations.
- Use `linear` timing for constant-rate progress bars or deterministic timelines; avoid unmotivated springs, overshoot, or bounce in serious informational work. When springs fit interactive feel, keep damping strictly convergent.
- Use stagger (`35-80ms` starting steps) only when order communicates sequence; cap total stagger so critical copy is never held invisible, and avoid sliding in every paragraph line by line.
- Scale duration reasonably over distance—bridge huge jumps via focus cuts or scale transitions instead of dragging objects across screen for seconds. Never block subsequent user input behind exit animations.
- Match motion to meaning: preserve object identity across state boundaries, distinguish conceptual schematics from measured telemetry, and hold open negative space where outcomes remain undefined.

## 3. UI & Web: Motion as Feedback

Model UI motion with explicit interruptible states (e.g., `closed -> opening -> open -> closing`) supporting mid-flight reversal, cancellation, and rapid re-triggering. Commit logical state immediately so actions never wait for animations to finish, and keep `aria-expanded`, keyboard focus, and DOM presence synchronized with visual state. Use FLIP or shared-element transitions for complex reorders while preserving focus stability.

Prefer native CSS transitions, CSS `@keyframes`, and Web Animations API; use SVG for bounded vector choreography and Canvas/WebGL only where object count or 3D demands it, without adding heavy libraries unnecessarily. Animate `transform` and `opacity` primarily, avoid layout thrashing and excessive filters/shadows, pause off-screen or background-tab loops (`visibilitychange`), and clean up timers/listeners on unmount.

Support keyboard, touch, rapid repeated triggers, cancellation, and viewport reflow. Never lock access behind hover-only triggers or scroll-jacking. Honor `prefers-reduced-motion`, provide pause/stop/hide controls for auto-playing non-essential motion exceeding 5 seconds, and prevent high-contrast large-area flashing. Reduced motion means replacing wide spatial jumps with calm instant updates or gentle low-amplitude fades—never merely shortening sweeping travel to `1ms`.

## 4. Video & Motion Graphics: Motion as Narrative

- Confirm distribution specs early (`1920x1080`, `16:9`, `24/25/30fps` common baseline; `60fps` when recording crisp UI screencasts). Re-compose vertical and square cuts natively instead of cropping widescreen frames blindly.
- Author a shot sheet and storyboard before animating keyframes, specifying start/end times, narration/captions, graphic change, primary action, hold, cut, and audio per beat. Derive shot duration from reading speed rather than forcing fixed 3-second beats.
- Read every caption and callout aloud at real speed; hold short phrases comfortably and never fly legends, units, and subtitles past simultaneously. Keep core content inside ~5-8% safe margins and clear of platform UI overlays.
- Explain mechanics via scale changes around shared coordinates, boundary crossings, and traced trajectories before defaulting to 3D cameras, artificial depth-of-field, camera shake, or whip zooms. Keep sightlines and color-field continuity intentional across cuts.
- Treat sound as an optional narrative layer—silence, ambient bed, restrained rhythm, or crisp confirmation cues. Respect asset licenses, skip gratuitous transition whooshes, mix voice cleanly to target loudness, and always provide captions, transcripts, or visual equivalents for essential audio information.
- Build programmatic video on deterministic frame functions `f(t)` (Remotion, Canvas/SVG, Blender, or headless frame capture)—never wall-clock timers, unseeded randomness, or live network calls during render. Render keyframes and low-res previews before final export, and audit any generative video assets for anatomy, legibility, and continuity.
- Deliver clean project sources, captions, and master codecs (e.g. H.264/MP4 for general distribution or alpha-capable formats where compositing requires it) rather than mistaking drafts for masters.

## 5. Slide & Print Timing

Keep presentation decks speaker-paced with object continuity checked against [Slides](../slides/guide.md). Editorial PDFs generate rhythm through page turns, margins, repetition, and quiet spreads—never embed playback loops unless delivering an explicitly interactive electronic edition.

## 6. Real Delivery & Quality Gate

Audit start/end keyframes, motion peaks, text hold windows, loop seams, frame rate/compression, audio/caption sync, and clipping. Interactive surfaces must additionally pass interruption, rapid re-trigger, reduced-motion, and reflow tests (use [audit_web.py](../../scripts/audit_web.py) for web deliverables). Watch every exported video end-to-end when a player is available; if playback review was skipped, disclose that limit.

[Motion Lab](../../examples/motion/motion-lab.html) is a deterministic offline 4-scene example—static by default, with play/pause, scrubbing, chapter jumps, and reduced-motion keyframe snapping. `window.worldstate.seek(seconds)` drives deterministic frame sampling for this example via [render_motion.py](../../scripts/render_motion.py); adapt your own renderer and visual motifs to fit each new project.
