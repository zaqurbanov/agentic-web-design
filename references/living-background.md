# Living backgrounds

A flat scene that moves and reacts can feel three-dimensional without any 3D model. The example here is a pond; the same layering works for a sea bed, a meadow, rain on glass or falling leaves.

## Layers, bottom to top

Build one layer at a time and check it in the browser before adding the next.

1. **One photo** of the empty scene. It is also the fallback when animation is off.
2. **Distortion:** a fragment shader (WebGL) shifts the photo's texture coordinates with a sum of many slow sine waves (the reference used 18) of different direction and length, so no repeat is visible.
3. **Light:** thin moving caustic lines, added on top of the photo.
4. **Creatures or objects drawn in code.** For a fish, bend the body along its spine with a wave that grows from head to tail.
5. **A soft shadow** under each, offset from the body. The offset is what reads as depth.
6. **A foreground** that passes over them (lily pads, leaves), a few pieces near the edges.
7. **Pointer reaction.**

## Pointer reaction

- Only creatures within a radius of the pointer react; the rest carry on.
- A fleeing fish turns in a curve and speeds up over about 0.5 s, then slows back to its normal pace. It never jumps or flips on the spot.
- The pointer leaves a short trail of rings that widen and fade in about 1 s.
- On touch screens, a tap does what the pointer does.

## Keep the page usable

- Text and buttons sit above the scene. Keep the area behind them calm or slightly darker so they stay readable.
- Pause when the tab is hidden or the scene is scrolled out of view, and cap the canvas pixel ratio (2 is enough) to save battery.
- With reduced motion, or without WebGL, show the still photo.
- A background supports the page's central idea. Use it where the mood is the message, not behind a long price list or a form.
