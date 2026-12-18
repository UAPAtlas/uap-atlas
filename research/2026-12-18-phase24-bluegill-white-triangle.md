# Phase 24 — What does the Bluegill white triangle obscure?

18 December 2026 · Honey Dew / UAP Atlas · [Phase 23 and transfer hashes](2026-12-18-phase23-bluegill-film-reconstruction.md)

The annotated still identifies a real obstruction in the lower part of the released picture. The arrow, lettering and player controls are annotations or interface elements. The underlying white wedge is in the MP4. We cannot locate the falling point from Alpha or Beta behind it without establishing camera position, orientation and event time. A position below the fireball in two images does not establish the same line of sight.

## A second candidate with matching camera specifications

The [1964 Project 8A.2 report](https://douglasjohnson.ghost.io/content/files/2025/05/Optical-phenomenology-ADA995489.pdf#page=1) carries identifiers POR-2036-V2 and WT-2036-V2. ADA995489 is the 1985 extract. [Johnson's interviews and footage](https://douglasjohnson.ghost.io/bluegill-triple-prime-nuclear-ufo/) identify two candidates suggested by Peter Kuran. The tables support keeping both open.

| Film | Station | Shared specifications | Distinguishing record |
|---|---|---|---|
| [95120](https://douglasjohnson.ghost.io/content/files/2025/05/Optical-phenomenology-ADA995489.pdf#page=173) | W19, aircraft 53120 | TRAID, XR, 25 mm, f/2.3, 16 fps | 30 ms exposure. [Results](https://douglasjohnson.ghost.io/content/files/2025/05/Optical-phenomenology-ADA995489.pdf#page=177) describe a good record. Compare adjacent W18 film 95119 for orientation if available. |
| [95318](https://douglasjohnson.ghost.io/content/files/2025/05/Optical-phenomenology-ADA995489.pdf#page=175) | C3, Johnston Island | TRAID, XR, 25 mm, f/2.3, 16 fps | 14 ms exposure. [Results](https://douglasjohnson.ghost.io/content/files/2025/05/Optical-phenomenology-ADA995489.pdf#page=179) place the burst low in frame and describe numerous shock waves. A crop could explain the more centered public image, but the crop is unverified. |

A reel label or uncropped edge with station information would distinguish the two more reliably than apparent brightness. Neither candidate is from aircraft 60376. If W19 proves correct, 95125 is a different camera on the same aircraft as the wedge footage. If C3 proves correct, 95327 is on the same island. Preserve both comparison targets.

## Reproducible measurements

Input was the 1,014-frame White Triangle Movie MP4 from Phase 23, SHA-256 90f5456d68846fd00b5967167de9f89be1d2088ba5bb9132ab4367291e2b396e. Decode with FFmpeg using `-vf scale=480:270 -pix_fmt gray -f rawvideo`. Reshape to (1014,270,480), convert to floating point before subtraction. Coordinates are zero-based from upper left, slice ends excluded. All times are 30 fps playback.

- For each successive pair, mean absolute pixel change over rows 20:245:2 and columns 85:395:2 peaks at transitions into frames 1, 625 and 313. The latter two occur at 20.83 and 10.43 seconds with mean changes of 99.0 and 96.2 on a 0–255 scale. From frame 750 (25 s) onward every sample differs from frame 750 by less than 0.46 on average. Treat the ending as effectively held, and avoid reading 33.8 seconds as continuous event time.
- Sample frames 330 through 600 every 30 frames (11–20 s). At row 180 find the largest left-to-right brightness drop across four pixels, with midpoint x from 220 to 242. The right edge stays at x 227–230, a three-pixel range at this resolution. This measures one edge in a limited interval. It does not demonstrate tracking of a descending target.
- Mean brightness within the wedge (rows 185:200, columns 210:220) rises from 209 to 244. A background sample (rows 55:70, columns 120:130) rises from 206 to 240. This weakens a simple constant-white digital overlay applied after all grading. An earlier physical mask, optical printing, a camera pointer or subsequent global processing could all produce changing brightness. The samples cannot identify paper or recover concealed detail.

## Evidence about how the wedge arose

Johnson reproduces a March 2025 reply from reviewer Ristvet describing removal of classified segments during tape review and favoring an in-camera pointer. He had not rechecked the master. Kuran proposed an enlarged frame marker after optical printing. These accounts give a plausible explanation, without a verified original-to-release comparison. A pointer could still obscure something. No authenticated record found here identifies a paper mask, the operator's intent or a craft behind it.

## Archival search and decision

Public web searches used the report title, both volume identifiers, ADA995489, Figure 5.31, Bluegill and Blue Gill variants, film numbers and KETTLE labels, including searches restricted to NARA, OSTI, DTIC and Internet Archive domains. These were indexed searches, not a complete holdings review.

- [Figure 5.31](https://douglasjohnson.ghost.io/content/files/2025/05/Optical-phenomenology-ADA995489.pdf#page=154) remains described in text. The [omission after printed p. 243](https://douglasjohnson.ghost.io/content/files/2025/05/Optical-phenomenology-ADA995489.pdf#page=187) still prevents comparison with the plate. No full copy surfaced.
- No authenticated full-frame 95218, 95125 frames 5999–6499, or 95327 timed sequence was located. Frame 6249 remains a prediction.
- No verified earlier copy showing the same view without the wedge surfaced. Other angles cannot substitute for a before-and-after comparison.

Prioritize a full-aperture scan of W19 or C3 with leader and margins, matched to the public sequence by multiple evolving shock fronts. Compare the earliest element, intermediate print and release at the same instant. If an earlier clean view exists, determine what was lost and at which generation. If the wedge exists on the camera original, a later release-stage addition becomes unlikely. Do not infer deliberate concealment from the missing report plates.

Research only. No outreach or changes to public ratings.
