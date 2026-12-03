# Hammond M3 Key Switch — R2

**8-CHANNEL AUDIO ANALOG SWITCH PROTOTYPE**

A through-hole, SPI-controlled analog switching module intended to replace the
switching contacts associated with **one Hammond M3 key**. The intended full key
function has **nine channels**; this board deliberately implements **only eight**
to test the approach. It is not a complete keyboard controller or a confirmed
drop-in mechanical replacement for the original key/contact assembly.

The PCB is marked **REV R2 | 2026-12-03** and carries the supplied
**zvanstefan & boki** logo.

> **Handover status:** the board is fully routed and geometrically checked, but
> has not been fabricated or bench-tested as part of this work. Audio quality,
> switching noise, signal-level limits, SPI timing and manufacturing suitability
> still require engineering review and testing. One known schematic/PCB BOM
> metadata warning remains for the ground net-tie NT1.

![Current R2 PCB](output/pcb-R2.png)

### R2 update — 2026-12-03

- Added **C30 = 100 nF** and **C31 = 10 µF** in parallel with R28,
  from **VREF_2V5 to GNDA**, before the LM358 buffer. C31 positive goes to
  VREF_2V5; negative goes to GNDA. These are not capacitors on VBIAS_2V5.
- The 10 kΩ/10 kΩ divider has 5 kΩ Thevenin resistance: approximately 50 ms
  filter time constant and 3.2 Hz cutoff. This does not guarantee click-free
  startup or defined initial 74HCT595 outputs.
- Existing component positions and all original copper tracks/vias preserved;
  added 16 constant-width tracks, with no additional vias or copper pours.
- Native ERC: zero violations. PCB DRC: zero geometric violations and zero
  unconnected items. The existing NT1 BOM-exclusion parity warning remains.
- All **168 electrical pads** verified against the schematic; original 164
  pin-to-net assignments unchanged. Tracks: **360 × 0.30 mm**, **117 × 0.80 mm**.
- Experimental assembly quotation BOM/CPL/RFQ files were removed at the owner's
  request. Current manufacturing scope is **bare-PCB fabrication only**.
- Latest fabrication package and notes:
  [`output/manufacturing/R2-20261203-01/`](output/manufacturing/R2-20261203-01/).
  The R1 package is historical; replace any previous JLCPCB R1 upload with R2.

## 1. Start here

Open the following project in **KiCad 10**:

```text
hammond_tonewheel_generator_extension_board.kicad_pro
```

The long filename is retained from the original project. Do not rename only one
of the project files: KiCad expects related project, schematic, board and design
rule files to remain associated.

### Authoritative files and current evidence

| File | Purpose |
| --- | --- |
| `hammond_tonewheel_generator_extension_board.kicad_pro` | Project settings |
| `hammond_tonewheel_generator_extension_board.kicad_sch` | Current circuit schematic |
| `hammond_tonewheel_generator_extension_board.kicad_pcb` | Current routed R2 PCB, including logo and markings |
| `hammond_tonewheel_generator_extension_board.kicad_dru` | Mandatory constant-width routing constraints |
| [Schematic PDF](output/schematic-R2.pdf) | Current R2 circuit with reference filtering |
| [Schematic XML netlist](output/schematic-R2.net.xml) | R2 pin-to-net reference |
| [R2 PCB preview](output/pcb-R2.png) | Latest full-board preview |
| [R2 bias detail](output/schematic-R2-bias.png) | C30/C31 filter wiring and polarity |
| [R2 verification](output/manufacturing/R2-20261203-01/checks/connectivity-widths.json) | Current exact widths, pad mapping and preservation checks |
| [R1 constant-width verification](output/constant-width-verification.json) | Historical R1 widths and schematic pad mapping |
| [R2 independent DRC report](output/manufacturing/R2-20261203-01/checks/drc.json) | Current saved-board check including schematic parity |
| [Latest working DRC report](output/drc_report.json) | R2 geometry/connectivity check; regenerated during work |
| [Routing history](output/routing-notes.md) | Detailed notes about the successive layout and width trials |
| `assets/zvanstefan-boki-original.jpg` | Original supplied logo |
| `assets/zvanstefan-boki-silkscreen.png` | Thresholded/cropped source used for PCB silkscreen import |

**The native KiCad files are the source of truth.** `output/` also contains
historical PDFs, netlists, previews and reports. Files named `revB`, `revC`,
`pcb-routed`, `pcb-compact`, `pcb-wide`, and `pcb-balanced` describe earlier
stages, not the current board. Historical schematic **D**, layout-development
**E**, and physical **R1** outputs predate **R2**. In particular, those older
schematics and fabrication files do not contain C30/C31 reference filtering.

## 2. Circuit architecture

### Analog signal path

Two **CD4066** quad analog switches provide eight independent channels:

```text
J1 INn -- 100 nF --+-- CD4066 switch --+-- 100 nF -- J2 OUTn
                  |                  |
                220 kΩ             220 kΩ
                  |                  |
                  +---- VBIAS_2V5 ---+
```

- **U1** handles channels 1–4; **U2** handles channels 5–8.
- **C1–C16:** 100 nF series coupling capacitors, two per channel.
- **R1–R16:** 220 kΩ bias resistors, one on each internal side of each switch.
- The bias connections are **between the coupling capacitors and the CD4066**,
  not directly on the external connector signals.
- All switches operate from the board's **+5 V supply**.

The values were supplied/approved for this prototype. The coupling capacitors,
source/load impedances, CD4066 on-resistance and allowable analog voltage swing
have **not** been qualified as an audio specification. Do not infer a guaranteed
bandwidth, distortion level or maximum input amplitude from the clean ERC/DRC.

### Buffered bias

**U4, LM358**, generates a nominal half-supply bias:

- **R27/R28 = 10 kΩ / 10 kΩ:** divide +5 V to nominal 2.5 V (`VREF_2V5`).
- **C30 = 100 nF, C31 = 10 µF:** filter `VREF_2V5` to GNDA, in parallel
  with R28. C31 positive is on the reference, not ground.
- **U4A:** unity-gain buffer; its output is `VBIAS_2V5`.
- `VBIAS_2V5` feeds all sixteen 220 kΩ bias resistors.
- **U4B:** configured as an unloaded voltage follower on `VREF_2V5`, rather than
  leaving the spare amplifier's inputs floating.
- **C29 = 100 nF:** local LM358 supply decoupling.

The LM358 ground and divider return use **GNDA**.

### Digital control

**U3 is a 74HCT595, not a 74HC595.** The expected controller is a 3.3 V device,
probably a Raspberry Pi Pico, while the register and analog switches run at 5 V.
The HCT input thresholds allow this interface; a 74HC595 powered at 5 V does not
guarantee recognition of a 3.3 V HIGH. Do not substitute HC without reviewing
logic-level compatibility.

| Function | U3 pin | Connection |
| --- | --- | --- |
| SER / serial data input | 14 | J3 MOSI |
| SRCLK / shift clock | 11 | Shared SCK on J3 and J5 |
| RCLK / storage-register clock | 12 | Shared LATCH on J3 and J5 |
| `/OE` | 13 | **Directly to GND**; outputs always enabled |
| `/SRCLR` | 10 | **Directly to +5 V**; active-low reset held inactive |
| QH′ / serial data output | 9 | J5 DATA_OUT |
| VCC / GND | 16 / 8 | +5 V / digital GND |

`/SRCLR` was never intended to float. An early horizontal +5 V symbol made it
look like an open end; the net was checked and the schematic redrawn clearly.
Do **not** connect it to ground for normal operation. It resets the shift
register, not the output storage register by itself.

The outputs connect **directly** to the CD4066 control pins:

| Channel | Register output | U3 pin | Switch control pin |
| --- | --- | --- | --- |
| 1 | QA | 15 | U1 pin 13 |
| 2 | QB | 1 | U1 pin 5 |
| 3 | QC | 2 | U1 pin 6 |
| 4 | QD | 3 | U1 pin 12 |
| 5 | QE | 4 | U2 pin 13 |
| 6 | QF | 5 | U2 pin 5 |
| 7 | QG | 6 | U2 pin 6 |
| 8 | QH | 7 | U2 pin 12 |

A HIGH turns its analog switch on. The parallel **QH, pin 7**, is different from
the serial **QH′, pin 9** used for daisy-chaining.

### Power, indicator and grounds

- **J4:** +5 V power entry.
- **C20 = 10 µF:** bulk capacitor beside the power connector.
- **C17, C18, C19 = 100 nF:** local decoupling for U1, U2 and U3.
- **D1 + R17 = 10 kΩ:** power indicator. The intentionally large resistor gives
  a relatively low LED current; brightness depends on the selected LED.
- **GNDA:** analog connector grounds, LM358 ground and bias-divider return.
- **GND:** CD4066/74HCT595 grounds, SPI grounds and digital-side supply returns.
- **NT1:** intentional single copper join between GNDA and GND, placed next to
  C20's negative-terminal area. It is a PCB net-tie, not a resistor to purchase.

Preserve the **star-ground intention** when editing. Do not add a blanket ground
pour or another connection that joins GNDA and GND away from NT1. There are
currently **no copper pours**; the return paths are routed tracks. External
wiring can also create additional ground joins, so review the complete system.

## 3. Connector pinouts

All connectors are **single-row, 2.54 mm pitch, through-hole headers**. Follow
pad numbers and pin-1 markings, not an assumed left/right orientation in a photo.

| Connector | Pins | Function |
| --- | --- | --- |
| J1 — analog input | 1–8 | IN1–IN8 |
| | 9 | GNDA |
| J2 — analog output | 1–8 | OUT1–OUT8 |
| | 9 | GNDA |
| J3 — SPI input | 1 | MOSI / SER IN |
| | 2 | SCK |
| | 3 | LATCH |
| | 4 | GND |
| J5 — daisy-chain output | 1 | DATA_OUT from U3 **QH′, pin 9** |
| | 2 | SCK, passed through |
| | 3 | LATCH, passed through |
| | 4 | GND |
| J4 — power | 1 | +5 V |
| | 2 | GND |

**Daisy-chain:** connect J5 of one board to J3 of the next, pin-for-pin. Each
module is powered separately through J4; the four-wire SPI link does not carry
+5 V. DATA_OUT is the register's serial output, not a direct copy of MOSI.

> **Voltage warning:** J5 DATA_OUT is approximately 5 V logic. It is suitable
> for the next powered 74HCT595 module, but must not be connected directly to a
> Raspberry Pi Pico GPIO input. SCK and LATCH remain the controller's forwarded
> signals; they are not regenerated by this board. Review sequencing and
> back-powering risks if connected modules can be powered independently.

### Firmware expectations

No controller firmware is included. A typical implementation should:

1. Establish a common digital ground and stable module power.
2. Keep LATCH low while shifting data; MOSI must be stable at the rising edge of
   SCK. SPI mode 0 is a reasonable starting configuration to verify on hardware.
3. Send **one byte per module**, then pulse LATCH high to update outputs together.
4. With MSB-first bytes, bit 0 maps to QA/channel 1 and bit 7 to QH/channel 8.
5. In a chain, send the farthest module's byte first and the nearest module's
   byte last, followed by one common latch pulse.
6. On startup, shift and latch zeros before enabling normal application behavior.

Because `/OE` is permanently LOW, the initial output state before firmware's
first latched update is **not guaranteed**. Startup switching or audio clicks
are accepted prototype risks, not solved features. There is no validated maximum
SPI clock, cable length or number of chained modules yet.

## 4. PCB and assembly decisions

| Property | Current choice |
| --- | --- |
| Outline | **80 × 90 mm** |
| Copper layers | **2** |
| Assembly | All electrical components through-hole |
| U1/U2 | DIP-14, 7.62 mm row spacing |
| U3 | DIP-16, 7.62 mm row spacing |
| U4 | DIP-8, 7.62 mm row spacing |
| Resistors | Axial DIN0207, 7.62 mm lead spacing |
| Nonpolar capacitors | Disc footprint, 5 mm lead spacing, nominal 5 mm body |
| C20 electrolytic | Radial, nominal 5 mm diameter / 2 mm lead spacing |
| LED | 3 mm THT |
| Mounting | Four 3.2 mm M3 holes, centres 5 mm from each edge |
| Hole-centre spacing | **70 × 80 mm** |
| Signal tracks | **Exactly 0.30 mm**, including audio, bias, SPI and controls |
| +5 V, GND, GNDA tracks | **Exactly 0.80 mm** |
| Neckdowns | **None** |
| Inter-net clearance used for routing | 0.20 mm |
| Copper-to-edge project minimum | 0.50 mm |
| Signal vias | 0.60 mm diameter / 0.30 mm drill |
| Power/ground vias | 0.80 mm diameter / 0.40 mm drill |
| Final routed copper | 477 track segments, 22 through vias |

There are **53 electrical schematic references including NT1**, plus four
mechanical mounting-hole footprints: 57 footprints and 168 electrical pads.
The actual circuit has four ICs, 19 resistors, 23 capacitors, five headers and one
LED; NT1 is fabricated copper rather than a fitted component.

These are generic KiCad library footprints, **not an approved purchasing BOM**.
Confirm actual manufacturer part numbers, DIP package variants, capacitor
dimensions/pitches, LED polarity and any desired IC sockets before ordering.
The board thickness, copper weight and fabrication service must also be
confirmed; geometric checks are not a current-capacity or thermal qualification.

### Width rules are deliberate

The final routing was rebuilt to maintain constant widths. Earlier attempts
simply widened existing tracks and left local narrow sections. Those attempts
were rejected and are retained only as historical outputs.

The `.kicad_dru` file enforces **both minimum and maximum** widths for the two
categories. Do not resolve a routing problem by adding a thinner segment or
relaxing the rule: find another path, use a via, or review the placement.

**The project's Default netclass still has the earlier 0.20 mm track-width
setting.** Current tracks have explicit widths, and the custom DRC rules enforce
the actual requirements. Select 0.30/0.80 mm explicitly in the router. A useful
future cleanup is to align named signal/power netclasses and the width dropdown
with the custom rules, then verify every net's assignment.

## 5. What changed during development

1. Built eight AC-coupled CD4066 channels from the supplied single-channel sketch.
   The initial design had a separate 100 kΩ/100 kΩ input divider per channel.
2. Selected **74HCT595** for 3.3 V controller compatibility at a 5 V board supply.
3. Replaced the per-channel dividers with the **LM358 buffered 2.5 V bias** and
   220 kΩ bias resistors on both internal sides of every switch.
4. Temporarily added eight 2.2 kΩ / 1 nF control filters and a 0 Ω `/OE` link.
5. Added **J5 daisy-chain output**, specifically from U3 **pin 9, QH′**.
6. Simplified the prototype by removing **R18–R25, C21–C28 and R26** entirely.
   Controls now connect directly, and `/OE` is directly grounded. Gaps in the
   reference numbering are intentional; do not assume parts are missing.
7. Created a fully through-hole layout with four M3 mounting holes, initially
   120 × 120 mm, then compacted it to **80 × 90 mm**, halving its area.
8. Rebuilt routing again to achieve **uniform 0.30/0.80 mm widths without
   neckdowns**. More vias were accepted instead of changing widths mid-route.
9. Added the supplied logo to lower-left **F.SilkS**, about **26 × 7.82 mm**,
   without changing copper. The logo is composed of 1,293 filled graphic
   rectangles, not a fitted footprint; take care when selecting/deleting it.
10. Replaced the development title with the final R1 name, description and date.
11. Added C30/C31 reference filtering and updated schematic/PCB markings to R2
    on 2026-12-03, without changing old connectivity, placement or copper.

Relevant Git checkpoints:

- `576510d`: original committed revision D project and outputs.
- `e6c44a9`: compact 80 × 90 mm baseline before the width trials.
- `9dce47b`: final constant-width R1 routing, rules, logo, markings and evidence.

The PDF revision labels and development notes reflect this history. A note
claiming a preview is “current” within an older historical section must not
override the native project or the current-file table above.

## 6. How this work was performed

The design was developed in **OpenCode using KiCad MCP Pro 4.26.0**, with
**KiCad 10.0.8**. Ordinary KiCad GUI editing is also valid; MCP is not required
to open or maintain the project.

For automated work, the policy was:

- Use KiCad-aware MCP tools for every schematic/PCB/library mutation. Do not
  patch `.kicad_sch`, `.kicad_pcb`, `.kicad_pro` or library files using text
  substitution or a custom file writer.
- Back up the project before substantial edits; save and reconcile live editor
  state before file-backed operations. Do not overwrite an editor's unsaved work.
- Query symbol pins and footprint data before wiring or placement.
- Build explicitly wired schematic blocks, then compare the **native exported
  netlist pin-for-pin** against the intended connections. ERC alone cannot prove
  that a legal connection is the intended one.
- Assign THT footprints through MCP, then use `pcb_sync_from_schematic` to
  transfer footprints/nets. This server's initial sync is file-backed; when
  using `allow_open_board=True`, save first and verify the requested GUI reload.
- Move footprints and create board objects through live IPC. Inspect real
  rendered output, not just tool success messages.
- Use native route previews/application where possible. For the final full
  reroute, a local **read-only Python geometry planner** used `pcbnew`, NumPy,
  Shapely and two-layer A* search. It respected pad/track clearance, mounting
  keepouts, fixed widths and via spacing. It produced JSON proposals only.
- Apply proposed copper through MCP, save, and run independent KiCad DRC.
  Failed width trials were rolled back through MCP; no exclusions were added
  to hide their errors.

The ad-hoc planning/application scripts lived in the development machine's
temporary workspace and **are not included in this repository**. This is a
handover of the resulting design and evidence, not a reproducible one-command
autorouter package. Do not depend on those temporary paths being available.

### MCP runtime compatibility workaround

The published server required `kicad-python<0.9`; its installed 0.8.0 client
failed to read the populated KiCad 10.0.8 board with:

```text
Missing type mapping for type.googleapis.com/kiapi.board.types.ReferencePoint
```

An **isolated environment** using `kicad-python==0.9.3` fixed the live-board
reads and was used for the subsequent validated edits. The original installation
was left untouched. This is a **tested local workaround outside the server's
declared dependency range**, not an upstream compatibility guarantee.

To reproduce that combination in a separate environment, with `uv` installed:

```sh
TOOL_ENV="$HOME/.local/share/pcb-hammond-mcp"
uv venv --python 3.13 "$TOOL_ENV"
printf 'kicad-python==0.9.3\n' > "$TOOL_ENV/overrides.txt"
uv pip install --python "$TOOL_ENV/bin/python" \
  --override "$TOOL_ENV/overrides.txt" 'kicad-mcp-pro==4.26.0'

# Initial read-only connection; run from this repository's directory.
"$TOOL_ENV/bin/kicad-mcp-pro" --transport stdio \
  --profile default --mode readonly --no-telemetry --project-dir "$PWD"
```

That last command starts an MCP stdio server; configure the same executable and
arguments in your MCP client rather than expecting an interactive console. For
editing, use the necessary profile with explicit owner approval:
`--profile expert --mode write`. `schematic_authoring` exposes schematic tools;
some narrower profiles did not expose all needed PCB mutation tools.

- Open the board in **PCB Editor** and enable KiCad's API under
  **Preferences → Plugins → Enable KiCad API**.
- Start with `kicad_get_version`, `kicad_set_project` and a live board summary.
  Confirm the actual project and editor before mutating anything.
- A separate HTTP/browser dashboard can use a different profile/project from
  the client's stdio process. Its “readonly” display does not necessarily
  describe the connection the agent is using. Cloud access is not needed.
- Some tool/API mismatches remain. For example, the board title-block setter
  rejected a `title` keyword with this combination; the final physical markings
  were added as silkscreen text. Do not assume the drawing title-block metadata
  matches the silkscreen automatically.
- `pcb_add_tracks_bulk` did not participate in the server's native transaction
  groups. Do not assume `pcb_begin_commit` makes every tool atomic.
- Schematic sync sometimes reported false footprint-name mismatches involving
  `Library:Footprint` versus `Footprint`. Do not blindly replace all footprints;
  inspect the actual library assignments and pad mapping first.
- Paginate tools such as `pcb_get_tracks`; asking for a very large page did not
  reliably return all objects.

Re-test the required operations after dependency changes. Do not silently
upgrade this workaround and assume previous results still apply.

## 7. Validation and known limitations

Recorded checks for the current topology/routing:

- Native schematic ERC: **0 violations**.
- Native PCB geometric DRC: **0 violations**.
- Unconnected PCB items: **0**.
- **168 electrical pads** matched the schematic's exported pin-to-net mapping.
- All component pads verified through-hole; four 3.2 mm mounting holes retained.
- Every track checked for the exact required width: **360 × 0.30 mm signal
  segments and 117 × 0.80 mm power/ground segments**, with no neckdowns.
- Subsequent logo and marking changes were silkscreen-only and rechecked.

### Known warning: NT1 BOM exclusion

Schematic-parity DRC reports:

```text
Footprint attributes don't match symbol:
'Exclude from bill of materials' settings differ
```

This concerns **NT1**. The footprint is excluded from the BOM while the schematic
symbol is not. It is a metadata mismatch, not a disconnected or shorted net.
Resolve the exclusion consistently in KiCad before release; **do not remove the
net-tie or suppress electrical checks to silence it**.

`--exit-code-violations` can therefore return a nonzero exit code even when
geometric violations and unconnected items are both zero. Read all report
sections, including `schematic_parity`; do not present that as an unconditional
clean sign-off.

### Re-run checks from the repository root

Use **absolute input paths**, particularly for schematic-parity DRC: a relative
board path triggered a schematic-loading assertion in the tested KiCad build.
The following commands produce reports/exports only, not project edits:

```sh
ROOT="$(pwd)"
NAME="hammond_tonewheel_generator_extension_board"
mkdir -p "$ROOT/output"

kicad-cli sch erc --format json --severity-all --exit-code-violations \
  -o "$ROOT/output/erc-current.json" "$ROOT/$NAME.kicad_sch"

kicad-cli sch export netlist --format kicadxml \
  -o "$ROOT/output/netlist-current.xml" "$ROOT/$NAME.kicad_sch"

kicad-cli pcb drc --schematic-parity --format json --severity-all \
  --exit-code-violations -o "$ROOT/output/drc-current.json" \
  "$ROOT/$NAME.kicad_pcb"

kicad-cli sch export pdf -o "$ROOT/output/schematic-current.pdf" \
  "$ROOT/$NAME.kicad_sch"
```

Review the reports, intended net membership and rendered sheets/board after
every relevant edit. Preserve the constraints file alongside the board.

## 8. Next steps for the next developer

1. Inspect the native design and confirm the exact components to purchase.
   Resolve the NT1 BOM metadata mismatch and align router netclasses with the
   fixed-width constraints.
2. Review the analog design against the actual Hammond signal amplitudes,
   source/load impedances and grounding arrangement. Validate the 100 nF coupling
   capacitors, 220 kΩ biasing and LM358 behavior for that use case.
3. Review mounting and connector access against the intended installation. The
   70 × 80 mm hole-centre pattern is not claimed to match an existing enclosure.
4. Select the fabricator/stackup, confirm its drill, annular-ring, mask and
   silkscreen limits, and check the small details of the rasterized logo.
5. Perform a final schematic/PCB/netlist review before generating manufacturing
   outputs. The **R2 Gerber/drill export** is in
   `output/manufacturing/R2-20261203-01/`; review its release notes and the
   fabricator's order preview before approval. Export is not bench validation.
6. Bring up with a current-limited 5 V supply: check supply polarity, grounds,
   nominal VREF/VBIAS, initial register programming, and one channel at a time.
7. Test all eight channels and a two-board daisy-chain, including startup/reset,
   switching clicks, leakage/crosstalk, distortion and practical SPI timing.
8. Decide whether control filtering or controlled output enable is needed from
   measurements. These parts were removed deliberately, not forgotten.
9. Design the **ninth channel** only after validating the eight-channel prototype.
   It needs additional switch/control capacity; it is not present on R2.

## 9. Repository practice

- Keep source changes and the corresponding verification evidence together.
- Create a checkpoint before substantial rerouting or circuit changes.
- Do not overwrite historical exports and call them current without clearly
  updating their names/documentation. Native project files always take priority.
- `.gitignore` excludes KiCad locks, local editor state, autosaves, automatic
  backups and MCP temporary state. Those are not collaboration artifacts.
- Use KiCad or validated MCP operations for design edits, never raw text patches
  to serialized KiCad source files.
- No license has been selected in this repository. Clarify licensing and logo
  usage permissions before redistribution beyond the intended collaboration.
