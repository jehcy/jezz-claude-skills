# Figma → HTML/CSS Complete Property Reference

## Table of Contents
1. [Document Structure](#document-structure)
2. [Display & Layout](#display--layout)
3. [Direction & Flow](#direction--flow)
4. [Sizing — Width](#sizing--width)
5. [Sizing — Height](#sizing--height)
6. [Spacing](#spacing)
7. [Alignment — Primary Axis](#alignment--primary-axis-justify)
8. [Alignment — Cross Axis](#alignment--cross-axis-align)
9. [Alignment — Individual Child](#alignment--individual-child-override)
10. [Alignment — Wrap Cross Axis](#alignment--wrap-cross-axis)
11. [Positioning](#positioning)
12. [Grid Layout](#grid-layout)
13. [Overflow & Scrolling](#overflow--scrolling)
14. [Fill / Background](#fill--background)
15. [Stroke / Border](#stroke--border)
16. [Corner Radius](#corner-radius)
17. [Effects — Shadows & Blur](#effects--shadows--blur)
18. [Typography](#typography)
19. [Opacity & Blend Modes](#opacity--blend-modes)
20. [Visibility & Interaction](#visibility--interaction)
21. [Prototyping → CSS Interactions](#prototyping--css-interactions)
22. [Export & Image](#export--image)
23. [Figma-Only Concepts](#figma-only-no-direct-css-equivalent)

---

## Document Structure

| Figma Term | HTML/CSS Equivalent |
|---|---|
| Page | Separate HTML document / route |
| Canvas | `<body>` |
| Frame | `<div>` |
| Section | `<section>` |
| Group | `<div>` (no layout, visual grouping only) |
| Component | Reusable HTML element / web component / React component |
| Instance | Usage of a component |
| Variant | Component state/variation (CSS class modifier, props) |
| Text | `<p>`, `<span>`, `<h1>`–`<h6>`, `<label>`, etc. |
| Rectangle | `<div>` with dimensions |
| Ellipse | `<div>` with `border-radius: 50%` |
| Line | `<hr>` / `<div>` with `border-top` / `border-bottom` |
| Vector | `<svg>` / `<path>` |
| Image | `<img>` / `background-image` |
| Slice | Screenshot/export region (no HTML equivalent) |
| Boolean operation (union/subtract/intersect/exclude) | SVG `<clipPath>` / CSS `clip-path` |
| Mask | CSS `mask-image` / `clip-path` / SVG `<mask>` |

## Display & Layout

| Figma Term | CSS Property | CSS Value |
|---|---|---|
| Auto Layout | `display` | `flex` |
| Auto Layout (wrap enabled) | `display` + `flex-wrap` | `flex` + `wrap` |
| Grid layout (rows & columns) | `display` | `grid` |
| No auto layout (free positioning) | `position` | `relative` + children `absolute` |

## Direction & Flow

| Figma Term | CSS Property | CSS Value |
|---|---|---|
| Vertical layout ↓ | `flex-direction` | `column` |
| Horizontal layout → | `flex-direction` | `row` |
| Reverse stacking order | `flex-direction` | `column-reverse` / `row-reverse` |
| Wrap | `flex-wrap` | `wrap` |

## Sizing — Width

| Figma Term | CSS Property | CSS Value |
|---|---|---|
| Hug contents | `width` | `auto` / `fit-content` |
| Fill container | `width` + `flex` | `100%` / `flex: 1` / `flex-grow: 1` |
| Fixed (e.g. 320) | `width` | `320px` |
| Min width | `min-width` | e.g. `200px` |
| Max width | `max-width` | e.g. `800px` |

## Sizing — Height

| Figma Term | CSS Property | CSS Value |
|---|---|---|
| Hug contents | `height` | `auto` / `fit-content` |
| Fill container | `height` + `flex` | `100%` / `flex: 1` / `flex-grow: 1` |
| Fixed (e.g. 400) | `height` | `400px` |
| Min height | `min-height` | e.g. `100px` |
| Max height | `max-height` | e.g. `600px` |

**Rule:** If any child is set to "Fill container", the parent cannot "Hug" on that axis — it switches to Fixed.

## Spacing

| Figma Term | CSS Property | CSS Value |
|---|---|---|
| Padding (uniform) | `padding` | e.g. `16px` |
| Padding top | `padding-top` | e.g. `8px` |
| Padding right | `padding-right` | e.g. `16px` |
| Padding bottom | `padding-bottom` | e.g. `8px` |
| Padding left | `padding-left` | e.g. `16px` |
| Padding (vertical + horizontal) | `padding` | e.g. `8px 16px` |
| Padding (all four) | `padding` | e.g. `8px 16px 12px 16px` |
| Gap between items | `gap` | e.g. `12px` |
| Horizontal gap (wrap mode) | `column-gap` | e.g. `12px` |
| Vertical gap (wrap mode) | `row-gap` | e.g. `8px` |
| Auto spacing | `justify-content` | `space-between` |
| Margin (via absolute position + constraints) | `margin` | e.g. `16px` |

## Alignment — Primary Axis (justify)

| Figma Term | CSS Property | CSS Value |
|---|---|---|
| Pack at start (← / ↑) | `justify-content` | `flex-start` |
| Pack at center | `justify-content` | `center` |
| Pack at end (→ / ↓) | `justify-content` | `flex-end` |
| Space between | `justify-content` | `space-between` |

## Alignment — Cross Axis (align)

| Figma Term | CSS Property | CSS Value |
|---|---|---|
| Align top / left | `align-items` | `flex-start` |
| Align center | `align-items` | `center` |
| Align bottom / right | `align-items` | `flex-end` |
| Align stretch | `align-items` | `stretch` |
| Baseline alignment | `align-items` | `baseline` |

## Alignment — Individual Child Override

| Figma Term | CSS Property | CSS Value |
|---|---|---|
| Align self top/left | `align-self` | `flex-start` |
| Align self center | `align-self` | `center` |
| Align self bottom/right | `align-self` | `flex-end` |
| Align self stretch | `align-self` | `stretch` |

## Alignment — Wrap Cross Axis

| Figma Term | CSS Property | CSS Value |
|---|---|---|
| Align wrapped rows start | `align-content` | `flex-start` |
| Align wrapped rows center | `align-content` | `center` |
| Align wrapped rows end | `align-content` | `flex-end` |
| Align wrapped rows stretch | `align-content` | `stretch` |
| Align wrapped rows space-between | `align-content` | `space-between` |

## Positioning

| Figma Term | CSS Property | CSS Value |
|---|---|---|
| Auto layout child (default) | `position` | `relative` (in flex flow) |
| Absolute position (pin icon) | `position` | `absolute` |
| Constraints: left | `left` | e.g. `0` |
| Constraints: right | `right` | e.g. `0` |
| Constraints: top | `top` | e.g. `0` |
| Constraints: bottom | `bottom` | e.g. `0` |
| Constraints: left + right | `left` + `right` | `0` + `0` (stretch) |
| Constraints: top + bottom | `top` + `bottom` | `0` + `0` (stretch) |
| Constraints: center horizontally | `left` + `transform` | `50%` + `translateX(-50%)` |
| Constraints: center vertically | `top` + `transform` | `50%` + `translateY(-50%)` |
| Constraints: scale | `width` / `height` | `%` based values |
| Z-index (layer order) | `z-index` | e.g. `1`, `10` |
| Canvas X / Y coordinates | `left` / `top` | pixel values |

## Grid Layout

| Figma Term | CSS Property | CSS Value |
|---|---|---|
| Columns grid | `display` + `grid-template-columns` | `grid` + `repeat(12, 1fr)` |
| Rows grid | `grid-template-rows` | e.g. `repeat(4, 1fr)` |
| Grid count | `grid-template-columns` | `repeat(N, ...)` |
| Grid gutter | `gap` / `column-gap` / `row-gap` | e.g. `24px` |
| Grid margin | `padding` (on container) | e.g. `0 64px` |
| Grid type: stretch | `grid-template-columns` | `repeat(N, 1fr)` |
| Grid type: center | `grid-template-columns` + `justify-content` | `repeat(N, Wpx)` + `center` |
| Grid type: left | `grid-template-columns` + `justify-content` | `repeat(N, Wpx)` + `start` |
| Grid span (child) | `grid-column` | `span 4` |

## Overflow & Scrolling

| Figma Term | CSS Property | CSS Value |
|---|---|---|
| Clip content: on | `overflow` | `hidden` |
| Clip content: off | `overflow` | `visible` |
| Scrolling: vertical | `overflow-y` | `auto` / `scroll` |
| Scrolling: horizontal | `overflow-x` | `auto` / `scroll` |
| Scrolling: both | `overflow` | `auto` / `scroll` |
| Scroll position | `scroll-behavior` | `smooth` / `auto` |

## Fill / Background

| Figma Term | CSS Property | CSS Value |
|---|---|---|
| Solid fill | `background-color` | e.g. `#FFB847` |
| Linear gradient | `background` | `linear-gradient(180deg, #FFB847, #323E4B)` |
| Radial gradient | `background` | `radial-gradient(circle, #FFB847, #323E4B)` |
| Angular gradient | `background` | `conic-gradient(from 0deg, #FFB847, #323E4B)` |
| Diamond gradient | — | No direct CSS equivalent (use SVG) |
| Image fill: fill | `background-size` | `cover` |
| Image fill: fit | `background-size` | `contain` |
| Image fill: crop | `background-size` + `background-position` | `cover` + specific position |
| Image fill: tile | `background-repeat` | `repeat` |
| Multiple fills | `background` (stacked) | Comma-separated backgrounds |
| Fill opacity | `background-color` alpha | `rgba(255, 184, 71, 0.5)` |

## Stroke / Border

| Figma Term | CSS Property | CSS Value |
|---|---|---|
| Stroke (all sides) | `border` | `1px solid #ccc` |
| Stroke weight | `border-width` | e.g. `2px` |
| Stroke color | `border-color` | e.g. `#757878` |
| Stroke: inside | `border` + `box-sizing` | `border-box` (default) |
| Stroke: outside | `outline` | `2px solid #ccc` |
| Stroke: center | `border` | (offset by half, rarely used in CSS) |
| Stroke per side (top only, etc.) | `border-top` / `border-bottom` / etc. | e.g. `border-bottom: 1px solid #ccc` |
| Stroke dash | `border-style` | `dashed` / `dotted` |
| Stroke dash (custom) | `stroke-dasharray` (SVG) | e.g. `5 3` |
| Stroke cap | `stroke-linecap` (SVG) | `round` / `butt` / `square` |
| Stroke join | `stroke-linejoin` (SVG) | `round` / `miter` / `bevel` |

## Corner Radius

| Figma Term | CSS Property | CSS Value |
|---|---|---|
| Corner radius (uniform) | `border-radius` | e.g. `8px` |
| Corner radius (per corner) | `border-radius` | `8px 0 0 8px` (TL TR BR BL) |
| Top-left radius | `border-top-left-radius` | e.g. `8px` |
| Top-right radius | `border-top-right-radius` | e.g. `8px` |
| Bottom-right radius | `border-bottom-right-radius` | e.g. `8px` |
| Bottom-left radius | `border-bottom-left-radius` | e.g. `8px` |
| Smoothing (iOS squircle) | — | No native CSS (approximate with SVG `clip-path`) |

## Effects — Shadows & Blur

| Figma Term | CSS Property | CSS Value |
|---|---|---|
| Drop shadow | `box-shadow` | `0 4px 8px rgba(0,0,0,0.1)` |
| Inner shadow | `box-shadow` | `inset 0 2px 4px rgba(0,0,0,0.1)` |
| Layer blur | `filter` | `blur(8px)` |
| Background blur | `backdrop-filter` | `blur(8px)` |
| Multiple shadows | `box-shadow` | Comma-separated values |
| Shadow X offset | — | 1st value in `box-shadow` |
| Shadow Y offset | — | 2nd value in `box-shadow` |
| Shadow blur radius | — | 3rd value in `box-shadow` |
| Shadow spread | — | 4th value in `box-shadow` |

## Typography

| Figma Term | CSS Property | CSS Value |
|---|---|---|
| Font family | `font-family` | e.g. `'Clash Display', sans-serif` |
| Font weight (Thin) | `font-weight` | `100` |
| Font weight (Extra Light) | `font-weight` | `200` |
| Font weight (Light) | `font-weight` | `300` |
| Font weight (Regular) | `font-weight` | `400` |
| Font weight (Medium) | `font-weight` | `500` |
| Font weight (Semi Bold) | `font-weight` | `600` |
| Font weight (Bold) | `font-weight` | `700` |
| Font weight (Extra Bold) | `font-weight` | `800` |
| Font weight (Black) | `font-weight` | `900` |
| Font size | `font-size` | e.g. `16px` |
| Line height (auto) | `line-height` | `normal` |
| Line height (px) | `line-height` | e.g. `24px` |
| Line height (%) | `line-height` | e.g. `1.5` / `150%` |
| Letter spacing (px) | `letter-spacing` | e.g. `0.5px` |
| Letter spacing (%) | `letter-spacing` | e.g. `0.02em` |
| Paragraph spacing | `margin-bottom` (on `<p>`) | e.g. `16px` |
| Paragraph indent | `text-indent` | e.g. `24px` |
| Text align: left | `text-align` | `left` |
| Text align: center | `text-align` | `center` |
| Text align: right | `text-align` | `right` |
| Text align: justified | `text-align` | `justify` |
| Vertical align: top | `vertical-align` / `align-self` | `top` / `flex-start` |
| Vertical align: middle | `vertical-align` / `align-self` | `middle` / `center` |
| Vertical align: bottom | `vertical-align` / `align-self` | `bottom` / `flex-end` |
| Text decoration: underline | `text-decoration` | `underline` |
| Text decoration: strikethrough | `text-decoration` | `line-through` |
| Text transform: uppercase | `text-transform` | `uppercase` |
| Text transform: lowercase | `text-transform` | `lowercase` |
| Text transform: title case | `text-transform` | `capitalize` |
| Truncate text (single line) | `overflow` + `text-overflow` + `white-space` | `hidden` + `ellipsis` + `nowrap` |
| Text resize: auto height | `height` | `auto` |
| Text resize: auto width | `width` + `white-space` | `auto` + `nowrap` |
| Text resize: fixed size | `width` + `height` | explicit values |
| Max lines (truncation) | `-webkit-line-clamp` + `display` + `overflow` | `3` + `-webkit-box` + `hidden` |
| OpenType features | `font-feature-settings` | e.g. `"liga" 1, "kern" 1` |
| Variable font axis | `font-variation-settings` | e.g. `"wght" 450` |

## Opacity & Blend Modes

| Figma Term | CSS Property | CSS Value |
|---|---|---|
| Layer opacity | `opacity` | e.g. `0.5` |
| Fill opacity | alpha channel | `rgba(...)` / `hsla(...)` |
| Blend mode: multiply | `mix-blend-mode` | `multiply` |
| Blend mode: screen | `mix-blend-mode` | `screen` |
| Blend mode: overlay | `mix-blend-mode` | `overlay` |
| Blend mode: darken | `mix-blend-mode` | `darken` |
| Blend mode: lighten | `mix-blend-mode` | `lighten` |
| Blend mode: color dodge | `mix-blend-mode` | `color-dodge` |
| Blend mode: color burn | `mix-blend-mode` | `color-burn` |
| Blend mode: hard light | `mix-blend-mode` | `hard-light` |
| Blend mode: soft light | `mix-blend-mode` | `soft-light` |
| Blend mode: difference | `mix-blend-mode` | `difference` |
| Blend mode: exclusion | `mix-blend-mode` | `exclusion` |
| Blend mode: hue | `mix-blend-mode` | `hue` |
| Blend mode: saturation | `mix-blend-mode` | `saturation` |
| Blend mode: color | `mix-blend-mode` | `color` |
| Blend mode: luminosity | `mix-blend-mode` | `luminosity` |
| Pass through (default for groups) | `isolation` | `auto` |
| Isolate blending | `isolation` | `isolate` |

## Visibility & Interaction

| Figma Term | CSS Property | CSS Value |
|---|---|---|
| Visible: on | `visibility` / `display` | `visible` / (present in DOM) |
| Visible: off (hidden) | `display` / `visibility` | `none` / `hidden` |
| Lock layer | — | No CSS equivalent (editor only) |
| Cursor (on prototype) | `cursor` | `pointer` / `default` / `grab` / etc. |

## Prototyping → CSS Interactions

| Figma Term | CSS Property | CSS Value |
|---|---|---|
| On hover | `:hover` pseudo-class | — |
| On click / tap | `:active` / JS `onClick` | — |
| On focus | `:focus` / `:focus-visible` | — |
| While pressing | `:active` | — |
| Mouse enter / leave | `:hover` / JS `mouseenter` `mouseleave` | — |
| Smart animate | `transition` | e.g. `all 0.3s ease` |
| Dissolve transition | `transition` + `opacity` | `opacity 0.3s ease` |
| Move in/out | `transition` + `transform` | `transform 0.3s ease` |
| Ease in | `transition-timing-function` | `ease-in` |
| Ease out | `transition-timing-function` | `ease-out` |
| Ease in and out | `transition-timing-function` | `ease-in-out` |
| Linear | `transition-timing-function` | `linear` |
| Custom bezier | `transition-timing-function` | `cubic-bezier(0.42, 0, 0.58, 1)` |
| Spring animation | `transition-timing-function` | `linear(...)` / JS animation library |
| Duration | `transition-duration` | e.g. `300ms` |
| Delay | `transition-delay` | e.g. `100ms` |
| Scroll to | `scroll-behavior` + anchor | `smooth` |
| Overlay (opens on top) | `position` + `z-index` | `fixed` / `absolute` + high z-index |
| Navigate to | `<a href>` / `window.location` / router | — |
| Swap overlay | Conditional render / JS toggle | — |

## Export & Image

| Figma Term | HTML/CSS Equivalent |
|---|---|
| Export as PNG | `<img src="file.png">` |
| Export as SVG | Inline `<svg>` or `<img src="file.svg">` |
| Export as JPG | `<img src="file.jpg">` |
| Export as PDF | `<a href="file.pdf">` / `<embed>` |
| Export @1x | Default resolution |
| Export @2x | `srcset="img@2x.png 2x"` |
| Export @3x | `srcset="img@3x.png 3x"` |

## Figma-Only (No Direct CSS Equivalent)

| Figma Term | Code Equivalent |
|---|---|
| Component property (boolean) | React prop / conditional render |
| Component property (text) | React prop / `children` |
| Component property (instance swap) | React prop / slot pattern |
| Variant | CSS class modifier / component prop |
| Auto layout "Packed" | Default flex behavior |
| Corner smoothing (squircle) | No native CSS — use SVG clip-path |
| Layout grid (visual overlay) | Dev tool only, not rendered |
| Annotations | Comments in code |
| Dev mode handoff | Browser DevTools |
