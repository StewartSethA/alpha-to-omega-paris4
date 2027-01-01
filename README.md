# From Alpha to Omega: Letter Boxes for PHerc. Paris 4

![Seven lines of PHerc. Paris 4 with every letter boxed](docs/img/paris4_20231221180251.jpg)
*PHerc. Paris 4, segment 20231221180251: 117 boxes over seven lines. Yellow: letter boxes with a letter class assigned (shown above the box). Blue: letter boxes with no letter class assigned. Green: gaps between lines. Orange pane: the column; magenta: the gutter. This segment has no line boxes in the release yet. Red: the human ink label, on the segment's surface render.*

> This is an initial release. It does not constitute an exhaustive labeling of the segments involved, for multiple reasons: we cannot see letters where ink detection is too weak, we cannot identify letters decisively where the ink is too ambiguous, and not all legible ink has been labeled yet; updates to ink labels and machine predictions may also reveal additional letters not yet covered. There may be errors, such as wrong letter assignments, occasional stray or erroneous annotations, or improper letter isolation. Some boxes are inferred from underlying ink predictions and page structure rather than from existing ink labels: their `boundary_basis` is 'inferred' (252 PHerc. Paris 4 and 149 fragment / PHerc. 172 letter boxes). Line and other structural annotations are not exhaustive either, even where letter boxes are present. Nothing in the dataset is advanced as a papyrological or expert reading, and community contributions, expansions and corrections are welcome.

![Line, interline, column and gutter boxes on PHerc. Paris 4](docs/img/paris4_structure_20231012184423.jpg)
*The page structure on segment 20231012184423, as released: text lines (blue), gaps between lines (green), the column (orange) and the gutter between columns (magenta), with the letter boxes on top (yellow: class assigned; light blue: unassigned) and the surface render with the human ink label beneath.*

## What it is

**2,033 letter boxes placed by a person in the labelling tool: 1,589 (78 %) with a letter class assigned, 444 unassigned**, on public Vesuvius Challenge segments of PHerc. Paris 4 (Scroll 1), the three Paris fragments and PHerc. 172 (Scroll 5), plus **226 structure boxes**: 89 lines, 104 interlines, 4 columns and 29 gutters. Structure boxes are useful as negative-ink regions when masked by positive ink labels, since not every region is truly rectangular, given the irregularity of some textual structures and line wander. Letter boxes are tightened to the ink, and 1,604 Scroll 1 boxes also sit as oriented 3-D boxes in the CT.

| | Segments | Letter boxes | class assigned | unassigned | Structure boxes |
|---|---:|---:|---:|---:|---:|
| PHerc. Paris 4 (Scroll 1) | 51 | 1,833 | 1,436 | 397 | 225 |
| Fragments 1-3, PHerc. 172 (Scroll 5) | 8 | 200 | 153 | 47 | 1 |

The first public letter boxes on PHerc. Paris 4 and the Paris fragments (HercuLabels 2027.01.01.1 has none there). On PHerc. 172 they add to HercuLabels' 1,038 named letters, which lie on a different unwrapped surface (max-unroll-20261230-vctomo) than the five 2024 segments used here; whether any coincide in the CT is not yet checked.

## What it gives you

The same boxes as parquet (`data/`), jsonl / csv, COCO JSON (`boxes.coco.json`, rotated boxes in `rbox`) and the HercuLabels letter schema (`letters.herculabels.parquet`). In the files, `kind` is `letter` (letter class assigned, in `reading`) or `unread letter` (letter class unassigned), or one of `line`, `interline gap`, `column`, `gutter`; the names are kept so existing loaders work. Coordinates are in each segment's own pixel grid, the grid of its tifxyz mesh, renders and ink labels, with `um_per_px` on every row; Scroll 1 boxes add a 3-D box in CT voxels (`box3d_*`). Every box was placed by a person in the labelling tool, drawn by hand or accepted from a template-search hit and labelled by hand; the tool did not record which of the two before 2027-01-01. Letter classes are the ones stored in the labeller today. Twenty-nine letter boxes that were saved in the same second as two or more others from the same browser (a batch save, not a sequence of single placements) carry the quality flag `provenance_uncertain` and are left out of the clean subset. No two letter boxes overlap by more than half; detector proposals, duplicates and boxes that do not fit their class are kept apart in `proposals.jsonl`, `duplicates.jsonl` and `rejected.jsonl`.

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

One annotator placed every box and assigned every letter class; boxes that fail the ink or reader checks carry `vetting_flags`.

## Licence

Data: CC BY-NC 4.0, as the Vesuvius Challenge scans and segments it is read from. Code: MIT.

## Citation

```bibtex
@misc{alpha_omega_letter_boxes_2027,
  title  = {From Alpha to Omega: Letter Boxes for PHerc. Paris 4},
  year   = {2027},
  note   = {Greek letter boxes placed by a person, with letter classes, quality flags and 3-D positions on public Vesuvius Challenge segments}
}
```

Credits: the Vesuvius Challenge open data (scans, segments, per-pixel maps, human ink labels); EduceLab-Scrolls for Scroll 1 and Fragments 1-3 (Parsons, Parker, Chapman, Hayashida, Seales 2023); HercuLabels for the letter schema.
