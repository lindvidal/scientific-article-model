# Map Figures

Reference guide for [SKILL.md](../SKILL.md): study-area maps, station networks and maps with zoomed insets.

---

## 1. Panel Layout

- Align the panels: a panel beside the main map has the same height; a panel below it has the same width. Uneven edges look like a mistake.
- Set panel sizes in millimetres and derive them from the map extents, so that the edges match and each map keeps its aspect. With the main map (a), panel (b) on the right and panel (c) below, where `ratio = latitude span / longitude span`:

```python
w_a = (fig_w - left - right - gap_x) / (1 + ratio_a / ratio_b)
h_a = w_a * ratio_a
w_b, h_c = h_a / ratio_b, w_a * ratio_c
```

- Give all panels the same aspect rule. `GeoDataFrame.plot` resets the aspect of the axes, which breaks the alignment: pass `aspect=None`, or call `ax.set_aspect(...)` after the last layer.
- Use the empty lower-right corner of this layout for the legend.

## 2. Insets

- Choose the extent so that each region named in the panel title fits whole. A cut region reads as missing data.
- Link each inset to the main map with one colour per inset: the rectangle on the main map, its tag, the frame of the panel and two dashed links from the rectangle to the panel corners.
- Start with `#0277BD` (blue) and `#008000` (green), with a rectangle and frame of about 1.2 pt and links of about 0.8 pt. Check that the inset colours differ from the region fills.
- Draw the links below the land and the stations, so that they hide no data. Keep them clear of titles, scale bars and tick labels. When a link cannot avoid them, drop the links and keep the coloured rectangle and frame.
- State the count inside each inset (`n = 1,683 in this inset`). Count every point in the rectangle, whatever its region, and compute the number from the data.

```python
from matplotlib.patches import ConnectionPatch

main_ax.add_artist(ConnectionPatch(
    rectangle_corner, panel_corner, main_ax.transData, inset_ax.transData,
    linestyle="--", linewidth=0.8, color=color, clip_on=False, zorder=0.5))
```

## 3. Map Elements

- **Scale bar:** two blocks, one black and one white, with a thin outline. Label 0, half and full length above the bar and put `km` at the end. Give each panel its own bar, because the scales differ. On a longitude/latitude map, convert the length at the central latitude of the panel: `degrees = km / (111.32 * cos(latitude))`.
- **North arrow:** a narrow two-tone arrow, black on the left and white on the right, with `N` above. One arrow on the main map is enough when all panels point north; place it in an empty corner.
- **Region borders:** thin and grey (about 0.3 pt, `#6B6B6B`), so that they do not compete with the stations.
- **Region colours:** use a qualitative palette whose neighbouring regions are easy to tell apart, and keep the same colour for each region in every paper of the group. For the seven homogeneous precipitation regions of Brazil, at 80% opacity:

| Region | Colour |
| :--- | :--- |
| Central | `#B3B3B3` |
| North | `#E5C494` |
| Northeast coast | `#FFD92F` |
| Semiarid | `#A6D854` |
| South | `#E78AC3` |
| Southeast | `#8DA0CB` |
| Southeast coast | `#FC8D62` |

- **Stations:** small dark dots, smaller on the main map than in the insets. Show the full network in a study-area map; quality classes belong in a results figure.
- **Coordinates:** `Longitude [degrees]` and `Latitude [degrees]`, with few ticks.

## 4. Legend

- Put symbols first (stations, inset rectangles), then a visible gap, then the region swatches under their own bold heading.
- Add the count to each entry (`Semiarid (n = 986)`). The region counts must add up to the total.

## 5. Checklist

- [ ] Panel edges align in height and width on the exported image.
- [ ] Each region named in a panel title is whole inside that panel.
- [ ] Inset counts come from the data, and region counts add up to the total.
- [ ] No link, label, arrow or scale bar covers a station or a title.
- [ ] Each panel has a scale bar with the correct length for its latitude.
- [ ] Region colours match the other papers and figures.
