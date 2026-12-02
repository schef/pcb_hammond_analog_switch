# PCB routing notes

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
