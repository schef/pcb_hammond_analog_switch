# Hammond M3 Key Switch — R2 fabrication export

Date: 2026-12-03. Board/schematic identification: R2.

**Export complete; final manufacturing release review remains INCOMPLETE.**
No order or payment has been made. This export supersedes R1 for the updated
circuit; do not combine R1 and R2 manufacturing files.

## Change

Added C30 (100 nF) and C31 (10 µF) from VREF_2V5 to GNDA, in parallel
with the lower divider resistor R28. C31 pin 1/positive is VREF_2V5;
pin 2/negative is GNDA. Neither capacitor is on the LM358 output VBIAS_2V5.
Existing 164 pin assignments, all original track/via geometry, and all old
component positions are unchanged. Added 16 tracks, no vias, no copper pours.
Silkscreen revision/date changed to REV R2 | 2026-12-03; STAR text repositioned.

Experimental BOM/CPL/assembly quotation artifacts were removed at the owner's
request. This package is bare-PCB only; no assembly or stencil outputs.

## Checks

- Direct native ERC: 0 violations (`checks/erc.json`).
- Direct native PCB DRC: 0 geometric violations, 0 unconnected items,
  1 existing NT1 BOM-exclusion schematic-parity warning (`checks/drc.json`).
- 168 electrical pads match the intended schematic netlist; all electrical
  component pads remain through-hole.
- 477 tracks: 360 at exactly 0.30 mm, 117 at exactly 0.80 mm. Zero neckdowns.
- 22 original vias retained. Four mounting holes and 80 x 90 mm outline retained.
- Native schematic render and native PCB preview inspected. Exported Gerbers
  and separated drills rendered independently and inspected, top and bottom.
- MCP JLCPCB/standard DFM profile checks passed with a manual-review warning
  for annular rings, copper-edge spacing and silkscreen limits.
- Exact source hashes and preservation evidence:
  `checks/connectivity-widths.json`.

## Fabrication files

`hammond_m3_key_switch_R2_JLCPCB.zip` contains seven Gerber layers and two
Excellon drill files, all fresh and non-empty. Its integrity was checked.
Manifest: `checks/artifact-manifest.json`, including file sizes and SHA-256.

The MCP exporter emits one mixed-plating drill file. The recorded packaging
script separates it using explicit KiCad tool-plating metadata, then checks
the complete drill-position/diameter multiset against the native original.
194 drill hits: 190 plated and 4 non-plated 3.2 mm mounting holes. The original
MCP exports are retained under `gerbers/`; ZIP members are under `upload/`.

Gerbonara emitted the same compatibility warnings as R1 (G90 after Excellon
header, extra RoundRect macro parameters); it parsed and rendered the files.
Missing paste-layer notices are expected for this THT bare-board package.

## Order review still required

Provisional recommended order: JLCPCB standard FR-4, two layers, 80 x 90 mm,
1.6 mm, 1 oz, green mask, white legend, lead-free HASL, individual boards.
Confirm service, quantity and these choices in the live order form; they are
not a recorded final purchase contract. Export guidance previously consulted:
https://jlcpcb.com/help/article/how-to-generate-gerber-and-drill-files-in-kicad-9

Before production, review the current manufacturer limits and uploaded preview,
especially fine logo detail, plated versus non-plated holes and layer alignment.
The NT1 BOM-exclusion warning remains disclosed, not suppressed or fixed by
changing copper. No enclosure model/fit check, bench testing or audio-performance
qualification has been performed. The low-level export does not imply a passed
project-level manufacturing sign-off.
