# From Alpha to Omega: Letter Boxes for PHerc. Paris 4

![Seven lines of PHerc. Paris 4 with every letter boxed](docs/img/paris4_20231221180251.jpg)
*PHerc. Paris 4, segment 20231221180251: 118 boxes over seven lines. Yellow: letter boxes with a letter class assigned (shown above the box). Blue: letter boxes with no letter class assigned. Green: gaps between lines. Red: the human ink label, on the segment's surface render.*

> This is an initial release. It does not constitute an exhaustive labeling of the segments involved, for multiple reasons: we cannot see letters where ink detection is too weak, we cannot identify letters decisively where the ink is too ambiguous, and not all legible ink has been labeled yet; updates to ink labels and machine predictions may also reveal additional letters not yet covered. There may be errors, such as wrong letter assignments, occasional stray or erroneous annotations, or improper letter isolation. Line and other structural annotations are not exhaustive either, even where letter boxes are present. Nothing in the dataset is advanced as a papyrological or expert reading, and community contributions, expansions and corrections are welcome.

![A fully boxed passage at the edge of the papyrus](docs/img/paris4_20230827161847.jpg)
*Segment 20230827161847 (turned upright): every letter of the passage boxed, up to the edge of the papyrus.*

![Line, interline, column and gutter boxes on PHerc. Paris 4](docs/img/paris4_structure_20231012184423.jpg)
*The page structure on segment 20231012184423 (six fully boxed lines), as drawn in the labeller: text lines (blue), gaps between lines (green), columns (orange) and the gutter between columns (magenta), with the letter boxes (yellow) on top and the surface render beneath.*

![Fragment 2 with letter boxes](docs/img/fragment2.jpg)
*Fragment 2 (PHerc. Paris 2 Fr 143): 47 boxes on the fragment's surface render, with the public ink label in red.*

## What it is

**2,041 hand-drawn letter boxes: 1,463 with a letter class assigned, 578 unassigned**, on public Vesuvius Challenge segments of PHerc. Paris 4 (Scroll 1), the three Paris fragments and PHerc. 172 (Scroll 5), plus **226 structure boxes**: 89 lines, 104 interlines, 4 columns and 29 gutters. Structure boxes are useful as negative-ink regions when masked by positive ink labels, since not every region is truly rectangular, given the irregularity of some textual structures and line wander. Letter boxes are tightened to the ink, and 1,631 Scroll 1 boxes also sit as oriented 3-D boxes in the CT.

| | Segments | Letter boxes | class assigned | unassigned | Structure boxes |
|---|---:|---:|---:|---:|---:|
| PHerc. Paris 4 (Scroll 1) | 51 | 1,841 | 1,351 | 490 | 225 |
| Fragments 1-3, PHerc. 172 (Scroll 5) | 8 | 200 | 112 | 88 | 1 |

## What it gives you

The same boxes as parquet (`data/`), jsonl / csv, COCO JSON (`boxes.coco.json`, rotated boxes in `rbox`) and the HercuLabels letter schema (`letters.herculabels.parquet`). In the files, `kind` is `letter` (letter class assigned, in `reading`) or `unread letter` (letter class unassigned), or one of `line`, `interline gap`, `column`, `gutter`; the names are kept so existing loaders work. Coordinates are in each segment's own pixel grid, the grid of its tifxyz mesh, renders and ink labels, with `um_per_px` on every row; Scroll 1 boxes add a 3-D box in CT voxels (`box3d_*`). Every box is human-drawn, and no two letter boxes overlap by more than half; detector proposals, duplicates and boxes that do not fit their class are kept apart in `proposals.jsonl`, `duplicates.jsonl` and `rejected.jsonl`.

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

One annotator drew every box and assigned every letter class; boxes that fail the ink or reader checks carry `vetting_flags`.

## Licence

Data: CC BY-NC 4.0, as the Vesuvius Challenge scans and segments it is read from. Code: MIT.

## Citation

```bibtex
@misc{alpha_omega_letter_boxes_2027,
  title  = {From Alpha to Omega: Letter Boxes for PHerc. Paris 4},
  year   = {2027},
  note   = {Hand-drawn Greek letter boxes with letter classes, quality flags and 3-D positions on public Vesuvius Challenge segments}
}
```

Credits: the Vesuvius Challenge open data (scans, segments, per-pixel maps, human ink labels); EduceLab-Scrolls for Scroll 1 and Fragments 1-3 (Parsons, Parker, Chapman, Hayashida, Seales 2023); HercuLabels for the letter schema.
