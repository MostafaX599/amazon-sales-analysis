# Dashboard design system

| Role | Value |
|---|---|
| Primary (header, main bars) | `#232F3E` |
| Accent (active page button) | `#FF9900` |
| Completed / Pending / Cancelled | `#1F7A5C` / `#E8A33D` / `#C2483D` |
| Page / card background | `#F3F4F6` / `#FFFFFF`, border `#E5E7EB`, radius 8 |
| Type | Segoe UI: page title 18 pt, visual title 11 pt, KPI 24 pt, labels 9 pt |

- Canvas 1280 x 720: header 0-64, slicer row 72-132, content 140-712, 8 px gutters.
- Status colours mean status everywhere and are not reused for anything else on the stacked charts and donut.
- Slicers are synced across the four pages. Status-specific KPI cards ignore the Status slicer and donut selection.
- The theme is stored in `theme.json` and embedded in the report.
