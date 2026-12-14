---
name: blender-reference-fidelity
description: Use on every Blender asset build, edit, rebuild, optimization or visual review, including Python, Geometry Nodes and MCP work on buildings, vehicles, props and individual parts. Verify real 3D structure against concepts, photos or the brief through per-part multi-angle inspection, independent audits and repeated repair. Pair with normal modeling skills.
---

# Blender Reference Fidelity

Own the comparison and correction work. The user should not need to point out a missing curve, opening or layer. Apply this alongside the production workflow from the first shape through the last changed part. For review-only work, diagnose and recommend corrections without modifying the asset. For a requested blockout or LOD, judge the features required at that stage and state its limits.

## Establish what must survive

1. Open the supplied images at useful resolution, including detail sheets and marked-up corrections. Map each feature to its controlling views. Use orthographic sheets for placement and counts, close-ups for construction, and perspective views for prominence and depth unless directed otherwise. Honor the latest correction. Distinguish visible facts from inferences. Resolve inconsistent generated views against other angles, approved dimensions and actual fit. Never replace the target with a convenient new concept. Recover missing images from project sources when possible. Never claim a match to an unseen image.
2. Break the asset into meaningful parts and assemblies. Keep a compact record for each distinct part, including small signature details. Record its reference region, count, proportions, silhouette, cross-section, depth order, connections, negative spaces and the view that would expose a wrong construction. Reuse an existing asset checklist if available. Carry unresolved items across turns.
3. With only a written brief, use its structural cues, any approved baseline and real construction logic. Still inspect the geometry from multiple angles. Label inferences and avoid inventing a missing reference or treating a first draft as the target.
4. Match each available camera using stable landmarks outside the feature under test. Check perspective, horizon, focal length, scale and a held-out landmark. Lock framing across revisions. Keep a shared scale between parts. Independently stretching crops to fit destroys evidence of proportion errors.

## Build the supporting form first

Model whatever creates the observed silhouette, parallax, occlusion and shadows. Trace the footprint. Mark flat runs, sharp changes of plane, tangent transitions, inflections and changing radii separately. Use deliberately angled planes where they preserve the profile. Blanket bevels, subdivision and rounding can erase the design just as easily as flattening. Vary cross-sections where the form bows, tapers, folds, steps or twists. Build real returns, holes, reveals, lips and thickness.

- A curved bay needs a curved or intentionally faceted wall, sill, reveals, frame and crown following the same path. A straight wall with curved strips fails. See the [three-view bay window comparison](references/bay-window.png) when a front silhouette hides a depth error. A recessed window needs a setback and jambs that occlude the pane from the side. A dark rectangle inside applied trim fails.
- A projecting colonnade needs setback behind it, columns meeting the base and overhead structure, and returns visible at both corners. Check that bridge members connect at their intended joints and preserve the reference's density, variation and visual weight.
- A widebody kit changes the arch profile and stance. Recoloring a mudguard fails. A door gap belongs at a panel boundary. An applied rod fails. Separate trim is valid where the reference shows attached trim. Trace a wrapping window through every bend, including where it crosses a beltline or turns onto another face. Check whether the glass itself should be planar.
- Hide decals, beads, trim and textures. If the defining form disappears, repair the host mesh or assembly. Smooth normals, painted shadows, floating rods and a favorable camera cannot establish missing volume.
- Preserve identity at the requested viewing distances. Spend geometry on contours, depth and gaps before microdetail. Simplify hidden work and reuse validated modules first. Do not quietly drop a feature to meet a guessed budget. Respect actual plot, scale, export and performance constraints.

## Inspect before propagating

Run this loop after **each distinct part**, after combining it into a section, and on the whole asset. Never replicate a defective prototype. For identical instances validate the master once, then check count, spacing, variants, corner cases, mirrored ends and intersections in context.

1. **Capture and actually open the images.** Place the reference crop beside the same region of the current build at comparable scale. Include its joins and enough context to judge size. Inspect every applicable supplied view, plus a raking three-quarter and a profile, top or section that would expose false depth. Use neutral clay without decorative layers and the assembled appearance. Check both close-up and intended gameplay distance. Extra viewpoints test construction even if the concept only shows one side.
2. **Test the hardest feature to fake.** Follow edges around corners. Compare landmarks, counts, voids, relative offsets and shadow breaks. For curvature, sample the same underlying surface at both ends and intermediate stations across multiple sections. Check what each ray hits. For a recess, check opening, jamb, pane and sill depths individually. Use a cutaway, wireframe or measured section when shading is ambiguous. See [measurement tools](references/measurements.md) for isolated Blender views and depth samples.
3. **Resolve subtle differences.** For tight fits, disputed shapes or remaining drift, use aligned overlays, silhouette masks or pixel differences on the relevant region. See [pixel comparison](references/measurements.md#compare-a-region). Inspect disagreement visually. Separate camera, lighting and material differences from geometry. Recheck the camera on unrelated anchors before editing the mesh. A strong pixel score cannot clear a failed feature.
4. **Repair the cause.** Record the discrepancy and corrective action. Treat a pointed-out flaw as a regression check. Search for the same construction mistake throughout the requested scope. Fix gross shape before trim. If the error survives, change method or rebuild the section from its profiles. Update dependent seams, livery, glass and attached parts. Re-render with the same cameras, open the new images and verify the intended change against both the reference and previous attempt. Invalidate stale evidence. Repeat without waiting for feedback.
5. **Check the assembly.** Orbit past the opposite side, rear, roof and exposed underside. Check symmetry where intended, deliberate asymmetry elsewhere, support contacts, floating pieces, clipping and flicker as the view moves. Inspect face orientation with backface culling for single-sided exports. Test open and closed states of requested moving parts. Use known dimensions or representative occupants for scale and clearances. A technically fitting rider on a toy-sized bike still fails the proportion check.

## Independent review

When permitted and available, use fresh visual subagents during construction and at final assembly. Cover **every distinct section** and its component crops. Review the first representative or difficult part **before reuse**. Batch related crops, splitting by region if details would be missed. Give reviewers the actual source images, current matched renders, revealing alternate views, brief and constraints. Withhold the builder's verdict, scores and suspected mistakes. Keep review read-only and separate from live Blender control. Reviewers do not delegate further.

> Inspect the images yourself. For each visible feature, cite the view and location, what the target shows, what the build shows, and the evidence for depth or missing structure. Identify omissions, shortcuts, proportion errors and regressions. Return pass, revise or insufficient evidence per feature and the most useful next view or correction. Separate uncertainty from observed defects.

Verify findings against the images. Resolve disagreements with a new view or measurement. Have a fresh reviewer recheck significant repairs. If delegation or image access is unavailable to a reviewer, perform a separate skeptical self-review from fresh views and disclose the limitation. Never describe self-review as independent.

## Decide from evidence

Keep a brief record such as `part | target view | latest build views | observation or measurement | repair and recheck | verdict`. Keep iterations in scratch space. Retain only useful evidence and required previews with the asset. Report decisive comparisons, independent findings and their resolution, remaining deviations and unverified areas concisely.

**Accept only when every required feature is supported by current evidence** and the assembly still works from the relevant angles. A generic score, a three-pass limit or a successful export cannot waive a mismatch. Recheck after optimization or export when it can change appearance. A confirmed omission means revise. Missing evidence means unverified. Continue while a useful correction or test is available. Stop chasing pixel noise once the required form and details hold at the intended scale. If a real constraint, missing source or unresolved design conflict blocks progress, preserve the best revision, finish independent checks and report the exact blocker without claiming completion.
