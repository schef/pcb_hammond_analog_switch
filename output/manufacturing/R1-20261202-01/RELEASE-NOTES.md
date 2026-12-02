# R1 fabrication export — 2026-12-02

## Status

**Export complete; manufacturing release verdict: INCOMPLETE.** This is a
review package, not an unconditional production approval. No order was placed.

Archive: `hammond_m3_key_switch_R1_JLCPCB.zip` (nine fabrication files only).
Exact file sizes and SHA-256 hashes: `checks/artifact-manifest.json`.
Saved design hashes: `checks/source-hashes.json`. Baseline Git commit: `070a3c6`.
Native PCB and schematic have no Git changes. The project file has a
top-level-sheet metadata change, retained rather than reverted.

## Intended order (recommendations, not a confirmed order contract)

JLCPCB standard bare FR-4 PCB, two layers, 80 x 90 mm, single board,
1.6 mm thickness, 1 oz copper, green mask, white legend, lead-free HASL,
five boards; no assembly, stencil or controlled impedance.
The service tier and all choices must be confirmed in the live order form.

Reference consulted 2026-12-02:
https://jlcpcb.com/help/article/how-to-generate-gerber-and-drill-files-in-kicad-9

## Export and verification

- Enabled KiCad MCP Pro manufacturing operating mode in the existing OpenCode
  server entry, keeping the expert profile and telemetry disabled.
- Exported seven Gerber layers and the native Excellon file through MCP.
- Native exporter produces mixed-plating drill data. `checks/package_export.py`
  separates tool blocks using explicit KiCad plating metadata, without changing
  coordinates, diameters or tool definitions. Original output is in `gerbers/`.
- Independently parsed original and separated drills using gerbonara 1.6.3:
  multiset equality for all positions/diameters, including multiplicity.
- 190 holes total: 186 plated and four 3.2 mm non-plated mounting holes.
- Both copper layers, both masks, both silkscreens and Edge.Cuts are present.
  Bottom silkscreen is intentionally empty artwork but a valid non-empty file.
- ZIP integrity checked; all nine members are non-empty, with no stale files.
- Fresh native DRC: zero geometric violations, zero unconnected items,
  one schematic-parity warning for NT1 BOM-exclusion metadata.
- Fresh native ERC: zero violations.
- MCP manufacturing gate: DFM profile checks passed for JLCPCB / standard,
  with manual-review warnings for annular rings, copper-edge spacing and text.
- MCP footprint parity gate flags H1-H4 because these four mechanical footprints
  are PCB-only; no electrical schematic component is missing from the board.
- Rendered actual packaged Gerbers plus separated drills with gerbonara;
  inspected top/bottom registration, mounting holes, pad openings and markings.
  See `checks/gerber-top.png` and `checks/gerber-bottom.png`.
- Renderer emitted compatibility warnings for G90 after the drill header and
  extra RoundRect macro parameters. It parsed the geometry; these warnings are
  recorded rather than treated as independent manufacturer acceptance.
- Paste, BOM and CPL are intentionally absent: this is a bare-board package.

## Required before release

1. Confirm the selected order's current manufacturing limits, especially
   annular rings, mask and silkscreen detail. The rasterized logo includes fine
   features; the renderer preview is not a printing-resolution guarantee.
2. Resolve or formally accept NT1's BOM-exclusion metadata warning. No circuit
   change or DRC exclusion was made to hide it.
3. Confirm the mechanical-only H1-H4 discrepancy in the release review.
4. Review the JLCPCB order preview: two layers, 80 x 90 mm, four non-plated
   mounting holes, correctly aligned plated pads, legible logo and R1 markings.
5. Final human approval before ordering/payment. Hardware, audio performance
   and enclosure fit remain untested; no enclosure model was checked.

The low-level MCP exports explicitly do not constitute a passed project release
gate. No gated manufacturing sign-off or approval record has been fabricated.
