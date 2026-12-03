# PCB routing notes

## CURRENT: R2 bias reference filter, 2026-12-03

- Added C30 100 nF and C31 10 µF from VREF_2V5 to GNDA, ahead of the LM358.
- C31 positive pad is VREF_2V5. No capacitor added to VBIAS_2V5.
- New positions: C30 (108, 110.5) mm / 90 degrees; C31 (122, 117) mm / 0 degrees.
- Added 16 tracks through MCP using reviewed native route previews. Existing
  tracks, vias and component positions remain unchanged.
- Final: 477 tracks (360 x 0.30 mm, 117 x 0.80 mm), 22 vias, no neckdowns.
- Native ERC: 0. Geometric DRC: 0. Unconnected items: 0. Existing NT1
  BOM-exclusion parity warning remains. 168 electrical pads match schematic.
- Physical revision/date: REV R2 | 2026-12-03. Current preview `pcb-R2.png`;
  fabrication package `manufacturing/R2-20261203-01/`.
- The older sections below describe R1 history, even where marked CURRENT.

## Silkscreen logo added, 2026-12-02

- User-supplied zvanstefan & boki logo placed in the marked lower-left region.
- F.SilkS only; top-left (52, 119) mm; size 26 x 7.82 mm, original aspect ratio.
- Source image preserved in `assets/zvanstefan-boki-original.jpg`; prepared
  black/white artwork in `assets/zvanstefan-boki-silkscreen.png`.
- Imported through MCP as 1,293 filled raster-row rectangles at 512 x 154 pixels.
- DRC: zero geometric violations and zero unconnected items. Exact comparison
  confirms no changes to copper, vias, footprints, nets or board setup.
- Current previews: `pcb-logo.png` and `pcb-logo-detail.png`.

## CURRENT: full reroute with constant widths, 2026-12-02

- Supersedes ALL previous width trials below. The entire board was rerouted
  while preserving component positions, outline, schematic connectivity and NT1.
- Every signal segment (audio, bias, SPI, controls) is exactly 0.30 mm.
  Every +5V, GND and GNDA segment is exactly 0.80 mm. ZERO neckdowns.
- 351 signal segments + 110 power/ground segments = 461 total; 22 through vias.
  Signal vias use 0.60/0.30 mm diameter/drill; power vias use 0.80/0.40 mm.
- Added custom KiCad .kicad_dru rules enforcing both minimum AND maximum
  widths for each category, so a future narrowing is a DRC error.
- Native saved-board DRC with these rules: zero geometric violations,
  zero unconnected items. All 164 schematic pin-to-net assignments match.
  The existing NT1 BOM-exclusion metadata warning remains.
- Current preview: `pcb-constant-width.png`; validation:
  `constant-width-verification.json`, `drc-constant-width-independent.json`.
- Routing was planned read-only, then applied through MCP only. No user
  project files were written by the planning scripts.
- This verifies geometry/connectivity/width consistency, not fabrication
  qualification or measured analog/SPI performance.

## Historical balanced-width trial, 2026-12-02

- Replaces the maximum-width trial below. Signal target (audio, bias, SPI,
  switch control): 0.30 mm. +5V/GND/GNDA target: 0.80 mm.
- Signals: 203 segments at 0.30 mm, 7 at 0.25 mm, 30 at 0.20 mm.
- Power/ground: 46 segments at 0.80 mm; remaining sections use local
  clearance-limited neckdowns from 0.20 to 0.75 mm. These exceptions are
  explicit; the rails are not uniformly 0.80 mm along their entire paths.
- 0.20 mm inter-net clearance and mounting keepouts retained. Component
  positions, nets, eight vias, board outline and star-ground join unchanged.
- Independent saved-board DRC: zero geometric violations and zero unconnected
  items. All 164 schematic pin-to-net assignments match. NT1's existing BOM
  attribute parity warning remains. Exact load/thermal/fabrication qualification
  remains outside this geometry-only verification.
- Widths are explicit segment overrides; the Default netclass was not changed.
- Current preview: `pcb-balanced.png`; reports: `balanced-width-verification.json`
  and `drc-balanced-independent.json`. Earlier width trials are historical.

## Wider-track trial, 2026-12-02

- Baseline compact layout committed as `e6c44a9` before changing widths.
- Widened 279 of 341 track segments, in 0.05 mm increments up to 1.00 mm.
  147 segments are now 1.00 mm; 62 constrained segments remain 0.20 mm.
- These are per-segment width overrides; the Default netclass stays 0.20 mm.
  Track paths, layers, nets, pads, component positions and all eight vias
  are preserved (API coordinate round-trip tolerance 0.00001 mm).
- Maintained 0.20 mm inter-net clearance, copper-edge spacing and mounting
  keepouts. First trial was rolled back after a keepout violation; the
  accepted second trial includes footprint-embedded keepout polygons.
- Independent native DRC: zero geometric violations, zero unconnected items.
  All 164 schematic pin-to-net assignments match. The existing NT1 BOM
  attribute parity warning remains.
- Current preview: `pcb-wide.png`; width counts: `track-width-verification.json`;
  independent DRC: `drc-wide-independent.json`. Previous compact preview
  shows the narrower baseline, not the current board.
- Width optimization is a geometric trial, not current-capacity or fabrication
  sign-off. Wider tracks do not replace analog-performance validation.

## Compact PCB revision E, 2026-12-02

- Placement reduced to 80 x 90 mm (7,200 mm²), a 50% reduction from
  120 x 120 mm (14,400 mm²).
- Same revision D circuit, all 51 electrical components retained, all THT.
- Four 3.2 mm M3 holes retained at 5 mm margins; hole-centre spacing
  is now 70 x 80 mm. Confirm enclosure compatibility with this new spacing.
- Old routing was removed through MCP before moving components; schematic
  connectivity is unchanged. Revision E is fully rerouted: 341 segments,
  8 through vias, zero geometric DRC violations and zero unconnected items.
- Independent saved-board verification confirms all 164 electrical pads
  match the revision D schematic. The existing NT1 exclude-from-BOM
  schematic-parity warning remains; no connectivity mismatch was found.
- Current preview: `pcb-compact.png`. Verification: `pcb-compact-verification.json`
  and `drc-compact-independent.json`. Previous larger-board exports below
  are historical and must not be used as the current layout.

## Previous larger-board evidence (historical)

## Revision D routed draft verification, 2026-12-02

- 398 track segments, 13 through vias, 55 footprints including four mounting holes.
- Independent native KiCad DRC on the saved board: zero geometric violations,
  zero unconnected items; one schematic-parity warning for NT1's
  exclude-from-BOM attribute (schematic and footprint disagree).
- All 164 electrical pads match the exported schematic's pin-to-net mapping.
- All component pads are plated through-hole; mounting holes are 3.2 mm NPTH.
- This remains a routed draft, not fabrication sign-off. The NT1 BOM metadata,
  exact parts, fabrication rules, routing quality and electrical performance
  require final review. No DRC exclusions were added to hide issues.

## Implementation

- Two-layer, through-hole assembly; current outline 80 x 90 mm.
- Four M3 mounting holes, 3.2 mm diameter, 5 mm from each board edge.
- J3 input: MOSI, SCK, LATCH, GND. J5 output: DATA_OUT, SCK, LATCH, GND.
- DATA_OUT comes exclusively from U3 pin 9 (QH'), not parallel output pin 7.
- DATA_OUT is 5 V logic. Do not connect it directly to a Pico input.
- Analog ground GNDA and digital ground GND remain separate nets, joined
  by NT1 beside the input bulk capacitor C20.
- Routing uses the current project's Default netclass: 0.20 mm tracks,
  0.20 mm clearance, 0.60/0.30 mm through vias. The first DATA_OUT route
  uses a wider 0.25 mm track. Native DRC is required after all routing.
- The rule set has NOT been qualified against a selected fabrication order,
  stackup, current budget, analog performance requirement or measured SPI
  timing. A DRC-clean board is not manufacturing or electrical sign-off.
- Component land patterns are generic THT selections, not an accepted BOM
  with exact manufacturer package dimensions. Confirm the purchased parts
  before fabrication (especially capacitor body size and lead spacing).
- Revision D removes R18-R25, C21-C28 and R26 entirely. U3 QA-QH now
  connect directly to the eight CD4066 control pins. U3 /OE (13) connects
  directly to GND. U3 /SRCLR (10) is on +5V (also verified in revision C);
  its schematic power connection was redrawn upright for clarity.
- No copper pours have been added during routing. Do not join GNDA and
  GND anywhere except the defined net-tie.
