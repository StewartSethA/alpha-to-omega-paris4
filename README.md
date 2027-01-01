# From Alpha to Omega: Letter Boxes for PHerc. Paris 4

![Four lines of PHerc. Paris 4 with every letter boxed](docs/img/paris4_20230929220926_a.jpg)
*PHerc. Paris 4, segment 20230929220926: 58 boxes over four lines. Yellow: letter boxes with the letter read. Blue: letters present but unread. Red: the human ink label (no surface render exists under this part of the segment).*

![Four lines of PHerc. Paris 4 with every letter boxed, over the surface render](docs/img/paris4_20231221180251_a.jpg)
*Segment 20231221180251: 54 boxes, every letter of the four lines boxed; green boxes mark the gaps between lines. Red human ink label on the segment's surface render.*

![Another full passage of segment 20230929220926](docs/img/paris4_20230929220926_b.jpg)
*Segment 20230929220926, further along: 56 boxes.*

![Another full passage of segment 20231221180251](docs/img/paris4_20231221180251_b.jpg)
*Segment 20231221180251, lower in the column: 55 boxes.*

![Fragment 2 with letter boxes](docs/img/fragment2.jpg)
*Fragment 2 (PHerc. Paris 2 Fr 143): 47 boxes, with the public ink label in red.*

![One example of each Greek letter](docs/img/alphabet.jpg)
*One boxed example of each letter, taken from the set and turned upright. Ξ has no clean example yet.*

## What it is

2,175 hand-drawn boxes on public Vesuvius Challenge segments of PHerc. Paris 4 (Scroll 1), the three Paris fragments and PHerc. 172 (Scroll 5): **1,463 read Greek letters, 578 letters present but unread, and 134 gaps between lines and gutters between columns.** Letter boxes are tightened to the ink, and 1,631 Scroll 1 boxes also sit as oriented 3-D boxes in the CT.

| | Segments | Read letters | Unread letters | Line / column gaps |
|---|---:|---:|---:|---:|
| PHerc. Paris 4 (Scroll 1) | 51 | 1,351 | 490 | 133 |
| Fragments 1-3, PHerc. 172 (Scroll 5) | 8 | 112 | 88 | 1 |

## What it gives you

The same boxes as parquet (`data/`), jsonl / csv, COCO JSON (`boxes.coco.json`, rotated boxes in `rbox`) and the HercuLabels letter schema (`letters.herculabels.parquet`). Coordinates are in each segment's own pixel grid, the grid of its tifxyz mesh, renders and ink labels, with `um_per_px` on every row; Scroll 1 boxes add a 3-D box in CT voxels (`box3d_*`). Every box is human-drawn, and no two letter boxes overlap by more than half; detector proposals and duplicates are kept apart in `proposals.jsonl` and `duplicates.jsonl`.

```python
import pandas as pd

boxes = pd.read_parquet("data/part1_paris4.parquet")
letters = boxes[(boxes.kind == "letter") & boxes.clean]
print(len(letters), "read letters on", letters.segment.nunique(), "segments")

one = letters.iloc[0]
print(one.segment, one.reading, one.um_per_px)                          # segment id, Greek letter, µm per pixel
print(one.box_x, one.box_y, one.box_w, one.box_h, one.box_angle_deg)    # box in segment pixels
```

## What it enables

Letter finders and letter readers for Scroll 1, the fragments and Scroll 5, and ink maps scored by the letters they make readable. More boxes make better readers: on 376 held-out boxes from five whole test segments, a letter reader's top-1 accuracy rises from **0.29 to 0.43** (top-3 0.47 to 0.62) as its training boxes grow from a quarter of the set to all of it.

One annotator drew and read every box; boxes that fail the ink or reader checks carry `vetting_flags`.

## Licence

Data: CC BY-NC 4.0, as the Vesuvius Challenge scans and segments it is read from. Code: MIT.

## Citation

```bibtex
@misc{alpha_omega_letter_boxes_2027,
  title  = {From Alpha to Omega: Letter Boxes for PHerc. Paris 4},
  year   = {2027},
  note   = {Hand-drawn Greek letter boxes with readings, quality flags and 3-D positions on public Vesuvius Challenge segments}
}
```

Credits: the Vesuvius Challenge open data (scans, segments, per-pixel maps, human ink labels); EduceLab-Scrolls for Scroll 1 and Fragments 1-3 (Parsons, Parker, Chapman, Hayashida, Seales 2023); HercuLabels for the letter schema.
