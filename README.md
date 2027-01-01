# From Alpha to Omega: Letter Boxes for PHerc. Paris 4

![Letter boxes with their Greek readings on PHerc. Paris 4](docs/img/paris4_20231012184423_a.jpg)
*PHerc. Paris 4, segment 20231012184423. Yellow: letter boxes with the letter read. Blue: letters that are present but unread. Green: gaps between lines. Red: the human ink label, on the segment's surface render.*

![Three lines of PHerc. Paris 4 text with letter boxes](docs/img/paris4_20231012184423_b.jpg)
*Same segment, lower in the column: three lines, each letter boxed and read.*

![A column edge of PHerc. Paris 4 with letter boxes](docs/img/paris4_20230827161847.jpg)
*Segment 20230827161847, at the edge of the papyrus (turned upright for reading).*

![Two lines of PHerc. Paris 4 with rotated letter boxes](docs/img/paris4_20230925090314.jpg)
*Segment 20230925090314. The boxes follow the slope of the writing.*

![Fragment 2 with letter boxes](docs/img/fragment2.jpg)
*Fragment 2 (PHerc. Paris 2 Fr 143), with the public ink label in red: read letters in yellow, unread letters in blue.*

![One example of each Greek letter](docs/img/alphabet.jpg)
*One boxed example of each letter, taken from the set and turned upright. Ξ has no clean example yet.*

## What it is

2,207 hand-drawn boxes on public Vesuvius Challenge segments of PHerc. Paris 4 (Scroll 1), the three Paris fragments and PHerc. 172 (Scroll 5): **1,490 read Greek letters, 583 letters present but unread, and 134 gaps between lines and gutters between columns.** Letter boxes are tightened to the ink, and 1,805 Scroll 1 boxes also sit as oriented 3-D boxes in the CT.

| | Segments | Read letters | Unread letters | Line / column gaps |
|---|---:|---:|---:|---:|
| PHerc. Paris 4 (Scroll 1) | 51 | 1,378 | 495 | 133 |
| Fragments 1-3, PHerc. 172 (Scroll 5) | 8 | 112 | 88 | 1 |

## What it gives you

The same boxes as parquet (`data/`), jsonl / csv, COCO JSON (`boxes.coco.json`, rotated boxes in `rbox`) and the HercuLabels letter schema (`letters.herculabels.parquet`). Coordinates are in each segment's own pixel grid, the grid of its tifxyz mesh, renders and ink labels, with `um_per_px` on every row; Scroll 1 boxes add a 3-D box in CT voxels (`box3d_*`).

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
