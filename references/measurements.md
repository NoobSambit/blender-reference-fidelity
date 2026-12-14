# Measurement tools

Both helpers are optional. Run from the skill directory or resolve the scripts relative to it, using absolute paths to inputs and a new scratch output folder for every revision. Open the resulting images. If a helper is unavailable or would omit part of the asset, use equivalent viewport, render, section and landmark checks.

## Inspect geometry

Use a saved snapshot that includes the latest changes. Keep the working scene open and untouched. Use the installed Blender executable in a separate background process. Example for a window facing world -Y with Z up:

```sh
blender -b --factory-startup --disable-autoexec "review.blend" --python-exit-code 1 --python scripts/inspect_shape.py -- --collection "Bay Window" --front=-Y --rows 0.12 0.56 0.94 --out "audit/r2-assembly"
blender -b --factory-startup --disable-autoexec "review.blend" --python-exit-code 1 --python scripts/inspect_shape.py -- --object "Curved wall" --object "Sill" --front=-Y --samples 33 --out "audit/r2-host"
```

- Repeat exact object or collection names as needed. Include the supporting structure. Run again with decorative parts excluded. Choose the side facing the viewer with `--front=X`, `--front=-X`, `--front=Y` or `--front=-Y`. For a rotated asset align a diagnostic copy or use custom local sections.
- Inspect `front.png`, `left_oblique.png`, `right_oblique.png`, `side.png` and `top.png`. These are isolated orthographic clay views with automatic framing. Also capture the actual matched concept cameras in context. Verify overall dimensions separately because automatic framing can hide scale changes.
- Read `depth.json`. Depth increases away from the viewer, measured in Blender units from the front of the selected bounds. Each row runs left to right at a fraction of total height above the base. The columns give offsets from the horizontal center. Check the first-hit object alongside each value. A null is a gap along that ray. Compare the same surface at corresponding stations. Use a common datum when comparing different selections.
- For a bowed wall compare intermediate depths with the straight chord between two end samples. Check the direction, amount, rhythm and transitions of the bow. A changing depth on a tilted plane alone proves no curvature. A jump may be a post hiding the pane. Isolate the pane or take another section. A narrow opening can fall between rays.
- The helper uses visible, evaluated mesh and convertible curve faces at the saved frame in the active view layer. Verify the face list against the intended parts. It treats glass as opaque, ignores surface textures and shader displacement, and can miss unrealized instances, render-only modifiers, linked procedurals or script-driven geometry with auto-execution disabled. Inspect those separately in the actual build. It never saves the scene.

## Compare a region

Use Python with Pillow 9.1+ outside Blender. Use lossless images in the same color space. The first image sets the pixel grid. The crop uses left, top, right, bottom in the reference after EXIF orientation, excluding right and bottom.

```sh
python scripts/compare.py concept.png render.png --crop 100 80 580 460 --out audit/r2-window
python scripts/compare.py target.png clay.png --anchors 100 100 200 200 500 100 1000 200 --check 300 300 600 600 --crop 100 80 580 460 --alpha --out audit/r2-mask
```

For already registered frames of equal size, omit anchors. Otherwise supply two widely separated landmark pairs, each in the order `referenceX referenceY buildX buildY`. The tool permits translation, uniform scale and rotation only. Supply a third pair with `--check` to measure residual error in reference pixels. If unrelated landmarks drift, fix camera projection first. For inconsistent concept perspective, report the uncertainty and rely on local ratios and structural evidence.

Open `review.png`, then inspect `overlay.png` and `difference.png` at native resolution. The board amplifies RGB error for visibility. The standalone difference is unamplified. `metrics.json` records registration and measurements. RGB differences include lighting, rendering noise and resampling. Use `--alpha` only for comparable, intentionally transparent cutouts. In `silhouette.png`, red means missing, cyan means extra and white means shared foreground. The overlap score is intersection divided by union at alpha 128. Even identical front masks can conceal a flat body behind curved trim. Check the profile and host depths before accepting.
