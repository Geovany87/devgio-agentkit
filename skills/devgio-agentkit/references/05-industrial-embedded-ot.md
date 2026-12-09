# Industrial, embedded and OT

Checked 2026-12-09. Offline code, analysis and simulation only. Agents never connect to or command live machines. Safety functions are the job of safety-rated hardware and a qualified engineer.

## Standards map
| Area | Standard | Current status |
|---|---|---|
| PLC languages | IEC 61131-3 | Edition 4.0 published 22 May 2025. Languages: Structured Text, Ladder Diagram, Function Block Diagram, Sequential Function Chart. Instruction List no longer listed. [V3] |
| Machine safety (PL) | ISO 13849-1:2023 | Performance levels PL a to e. [V2] |
| Machine safety (SIL) | IEC 62061:2021 (+AMD1:2024, AMD2:2026) | Machinery sector of IEC 61508; SIL 1 to 3 in practice. IEC 61508 itself defines SIL 1 to 4. [V1] |
| OT security | IEC 62443 series | Zones and conduits (3-2), security levels SL 1 to 4 (3-3), product development (4-1), component requirements (4-2). Check the IEC webstore for current edition years. |
| Plant model | ISA-95 / IEC 62264 | Levels 0 to 4, enterprise to control integration. |
| Manufacturing KPIs | ISO 22400-2:2014 | Defines KPIs including OEE. [V2] |
| Pub/sub machine data | MQTT + Eclipse Sparkplug 3.0 | Sparkplug 3.0 (Dec 2022) = ISO/IEC 20237:2023. [V3] |
| Field and controller data | OPC UA; OPC UA FX | FX (formerly "OPC UA over TSN") is releasing in stages; controller-to-controller done, controller-to-device in progress. [V2] |

## CNC programming
Give each control its own start block; there is no universal line.
- **Fanuc / Haas (ISO dialect) safe start, inch example:** `G20 G17 G40 G49 G80 G90 G94` then work offset (`G54`). Use `G21` for metric.
- **Siemens SINUMERIK (native mode)** uses different words (for example `D0` to cancel tool offset, `MCALL` to cancel modal cycles); the ISO-style codes apply only in ISO dialect mode.
- Fanuc Macro B: use local variables for parameters, check ranges with alarms (`#3000`), comment every variable.
- Every program: header comment (part, material, setup, tools, offsets), safe start, tool change sequence, safe retract, end. Verify in a CAM simulator or control simulator before any machine run. First article run with single block and reduced rapid.

## PLC programming
- State machine per sequence (idle, starting, running, stopping, faulted) in Structured Text or SFC; ladder for simple interlocks if the plant prefers it.
- Tag naming convention and an I/O list with signal type, range, units and fail-safe state.
- Alarms: priority, message, cause, operator action. Latch faults; require reset.
- **Safety:** emergency stops, guards and light curtains are wired to safety relays or a safety PLC rated to the PL or SIL from the risk assessment. Standard PLC code may monitor them but never replaces them.
- Test plan: simulation (for example CODESYS or the vendor's simulator), then FAT, then SAT with lockout/tagout for any physical work.

## SCADA, HMI and data
- Unified Namespace: one MQTT broker hierarchy following ISA-95 (enterprise/site/area/line/cell), Sparkplug B for typed device data.
- Historian: time-series database (for example TimescaleDB or InfluxDB) storing value, quality and source timestamp. Store and forward at the edge on network loss.
- OEE = Availability x Performance x Quality, per ISO 22400 definitions; show the formula and the time base next to each number.
- Predictive maintenance: split train and test by time; compare against a simple baseline (thresholds, trend); keep a person deciding on maintenance actions.
- Read-only from control networks unless an OT security review approves writes. Remote access only through an approved, logged gateway.

## Embedded and firmware
- Targets such as STM32, ESP32, RP2040/RP2350; C (C11 or C17), C++ (C++17/20) or Rust (embedded-hal); FreeRTOS or Zephyr.
- No heap allocation in real-time paths; bounded loops; short ISRs that defer work to tasks.
- Hardware watchdog serviced only from a healthy main loop; brown-out detection on.
- Buses: I2C, SPI, UART/RS-485, CAN/CAN FD with timeouts and error counters.
- Signed OTA updates with A/B slots and rollback on failed boot.
- Check the datasheet and errata for register details; state toolchain and versions.
- FPGA: Verilog/SystemVerilog or VHDL, simulate with a testbench before synthesis, meet timing with margin.
