# From Alpha to Omega: Letter Boxes for PHerc. Paris 4

Release **2027.01.01.2** (changelog below).

![Four fully boxed lines of PHerc. Paris 4](docs/img/paris4_20230929220924.jpg)
*PHerc. Paris 4, segment 20230929220924 (rotated so the text lines are horizontal; 3000 px wide, 62.3 mm by 29.0 mm of papyrus): four text lines in which every letter of the human ink label is boxed. Yellow: letter boxes with a letter class assigned (shown above the box); light blue: no letter class assigned; blue panes: text lines (filled); green outlines: gaps between lines. Red: the human ink label, on the segment's surface render.*

> This is an initial release. It does not constitute an exhaustive labeling of the segments involved, for multiple reasons: we cannot see letters where ink detection is too weak, we cannot identify letters decisively where the ink is too ambiguous, and not all legible ink has been labeled yet; updates to ink labels and machine predictions may also reveal additional letters not yet covered. There may be errors, such as wrong letter assignments, occasional stray or erroneous annotations, or improper letter isolation. Some boxes are inferred from underlying ink predictions and page structure rather than from existing ink labels: their `boundary_basis` is 'inferred' (252 PHerc. Paris 4 and 149 fragment / PHerc. 172 letter boxes). Line and other structural annotations are not exhaustive either, even where letter boxes are present. Nothing in the dataset is advanced as a papyrological or expert reading, and community contributions, expansions and corrections are welcome.

![Line, interline, column and gutter boxes on PHerc. Paris 4](docs/img/paris4_structure_20230929220924.jpg)
*The page structure of the same passage, same frame: text lines (blue panes), gaps between lines (green panes), letter boxes on top. Both views show the same frame, cut to the lines, after rotating the render, the ink label and all boxes together; the passage was chosen automatically as a window where every text line in frame is boxed (letter boxes cover at least 95 % of the human ink, line boxes too) and the gaps between the lines are boxed.*

## What it is

**2,033 letter boxes drawn by the annotator, some of them proposed automatically (template search) and approved and labelled by the annotator: 1,589 (78 %) with a letter class assigned, 444 unassigned**, on public Vesuvius Challenge segments of PHerc. Paris 4 (Scroll 1), the three Paris fragments and PHerc. 172 (Scroll 5), plus **260 structure boxes**: 123 lines (89 drawn by the annotator, 34 derived: line boxes derived from the spans between human interline boxes), 104 interlines, 4 columns and 29 gutters. Structure boxes are useful as negative-ink regions when masked by positive ink labels, since not every region is truly rectangular, given the irregularity of some textual structures and line wander. Letter boxes are tightened to the ink, and 1,604 Scroll 1 letter boxes also come with their curved footprint in the CT (surface points and normals under the box).

| | Segments | Letter boxes | class assigned | unassigned | Structure boxes |
|---|---:|---:|---:|---:|---:|
| PHerc. Paris 4 (Scroll 1) | 51 | 1,833 | 1,436 | 397 | 259 |
| Fragments 1-3, PHerc. 172 (Scroll 5) | 8 | 200 | 153 | 47 | 1 |

The first public letter boxes on PHerc. Paris 4 and the Paris fragments (HercuLabels 2027.01.01.1 has none there). On PHerc. 172 they add to HercuLabels' 1,038 named letters, which lie on a different unwrapped surface (max-unroll-20261230-vctomo) than the five 2024 segments used here; whether any coincide in the CT is not yet checked.

## What it gives you

The same boxes as parquet (`data/`), jsonl / csv, COCO JSON (`boxes.coco.json`, rotated boxes in `rbox`) and the HercuLabels letter schema (`letters.herculabels.parquet`). In the files, `kind` is `letter` (letter class assigned, in `reading`) or `unread letter` (letter class unassigned), or one of `line`, `interline gap`, `column`, `gutter`; the names are kept so existing loaders work. Coordinates are in each segment's own pixel grid, the grid of its tifxyz mesh, renders and ink labels, with `um_per_px` on every row; For Scroll 1 letter boxes, `data/part1_paris4.surface.parquet` gives the 3-D letter as the segment's surface points (`points_zyx`, CT voxels of volume 20230205180739) and unit normals (`normals_zyx`) on a 16-pixel grid inside the tightened box, with the ink band `band_vox` (6 voxels) along the normal; the flat `box3d_*` fields are kept as a deprecated approximation (`box3d_status`). Letter classes are the ones stored in the labeller today. No two letter boxes overlap by more than half, and a box overlapping two or more others by more than a quarter is flagged `multiple_overlap`; detector proposals, duplicates and boxes that do not fit their class are kept apart in `proposals.jsonl`, `duplicates.jsonl` and `rejected.jsonl`.

```python
import pandas as pd

boxes = pd.read_parquet("data/part1_paris4.parquet")
letters = boxes[(boxes.kind == "letter") & boxes.clean]
print(len(letters), "letter boxes with a class on", letters.segment.nunique(), "segments")

one = letters.iloc[0]
print(one.segment, one.reading, one.um_per_px)                          # segment id, Greek letter, µm per pixel
print(one.box_x, one.box_y, one.box_w, one.box_h, one.box_angle_deg)    # box in segment pixels
```

## What it enables

Letter finders and letter readers for Scroll 1, the fragments and Scroll 5, and ink maps scored by the letters they make readable. More boxes make better readers: on 376 held-out boxes from five whole test segments, a letter reader's top-1 accuracy rises from **0.29 to 0.43** (top-3 0.47 to 0.62) as its training boxes grow from a quarter of the set to all of it.

One annotator drew or approved every box and assigned every letter class; boxes that fail the ink or reader checks carry `vetting_flags`.

## Provenance and versions

Each row says where it comes from, as HercuLabels does: `evidence` (the category: `annotator_box`, a box the annotator drew in the project's labeller, or
one proposed automatically by template search that the annotator approved and labelled), `made_by` (the labeller's record of how the box was made:
`draw`, `putative_hit`, ... from 2027-01-01; `legacy_unrecorded` for boxes made before the labeller recorded it), `made_by_inferred` and
`made_by_basis` where the stored record shows more. `catalogue.json` describes each segment (zone): specimen, canvas and pixel size, annotator and tool,
categories and row counts, the ink label under the boxes and the models behind it, 3-D prize status, cross-validation fold, the structure boxes
that vouch for blank papyrus, licence (SPDX) and quality flags.

Line boxes derived from the spans between human interline boxes (`evidence` = `derived`, `made_by` = `derived_from_interlines`; the two interline ids are in `made_by_basis`) are not human-drawn.

Every record keeps its `id` and carries a `version`. The version goes up when its drawing, its letter class, its 3-D geometry or what is said about
its provenance changes. Nothing is deleted: earlier versions stay under `versions/<release>/`, and `versions.json` lists every release (date, who,
code commit, what changed, the sha256 of every file it reads), every record's versions with what changed, and the records withdrawn with the reason.

## Changelog

- **2027.01.01.2**: 34 line boxes added, line boxes derived from the spans between human interline boxes (`evidence` = `derived`, `made_by` = `derived_from_interlines`, `made_by_basis` names the two interline ids; they are not human-drawn); where a human line box already covers the span (IoU > 0.5) the human box is kept. A derived line whose span holds no letter-box centre although the segment has letters carries the flag `no_letter_inside` and is not clean.

- **2027.01.01.1**: letter classes taken from the labeller's current records (114 boxes gained a class); 25 boxes withdrawn in the labeller as
  duplicates replaced by the copies kept there; 7 records withdrawn (listed in `versions.json`); the 3-D letter is now the curved footprint under the
  tightened box (the flat box covered a median 20 % of the surface under the letter, the footprint 100 %); quality flag `multiple_overlap`;
  per-row provenance, `catalogue.json`, `versions.json`.
- **2026.12.31.1**: first release (`versions/2026.12.31.1/`).

## Reviews and corrections

Corrections and reviews are welcome as GitHub issues on this repository (segment, record `id`, what is wrong). A review is recorded beside the
data; it never changes a label by itself. An accepted correction becomes a new version of that record in the next release.

## Licence

Data: CC BY-NC 4.0, as the Vesuvius Challenge scans and segments it is read from. Code: MIT.

## Citation

```bibtex
@misc{alpha_omega_letter_boxes_2027,
  title  = {From Alpha to Omega: Letter Boxes for PHerc. Paris 4},
  year   = {2027},
  note   = {Greek letter boxes with letter classes, quality flags and 3-D positions on public Vesuvius Challenge segments}
}
```

Credits: the Vesuvius Challenge open data (scans, segments, per-pixel maps, human ink labels); EduceLab-Scrolls for Scroll 1 and Fragments 1-3 (Parsons, Parker, Chapman, Hayashida, Seales 2023); HercuLabels for the letter schema.
