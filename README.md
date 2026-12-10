<p align="center">
  <img src="assets/hero-banner.svg" alt="Badge3D Coin Generator" width="100%">
</p>

<h1 align="center">Badge3D Coin Generator</h1>

<p align="center">Parametric 3D coin and relief mesh generator with WebGL studio, FDM slicer, and Model Context Protocol server.</p>

<p align="center">
  <img src="https://img.shields.io/badge/version-2.8.0-blue?style=flat-square" alt="version">
  <img src="https://img.shields.io/badge/license-MIT-green?style=flat-square" alt="license">
  <img src="https://img.shields.io/badge/python-%3E%3D3.9-3776AB?style=flat-square" alt="python">
  <img src="https://img.shields.io/badge/tests-pytest-yellow?style=flat-square" alt="tests">
</p>

| | | | |
| --- | --- | --- | --- |
| **Studio `127.0.0.1:8084`** | **Pure Python, zero deps** | **STL / OBJ / GLB / G-code** | **9 MCP tools over stdio** |

## 30-Second Quickstart

```bash
git clone https://github.com/1nc0gn30/badge3d-coin-generator.git
cd badge3d-coin-generator
python3 -m pip install -e .

# Start the WebGL Studio & REST API on 127.0.0.1:8084
python3 server.py --host 127.0.0.1 --port 8084
```

Open `http://127.0.0.1:8084` in a browser, or check health:

```bash
curl -s http://127.0.0.1:8084/api/health
badge3d-coin-generator --status --json
```

```mermaid
flowchart LR
    CLI["CLI (generate / slice / edge / serve / mcp)"] --> CORE["CoinGenerator + Mesh Engine"]
    CORE --> EXPORT["STL / OBJ / GLB / glTF"]
    CORE --> SLICE["Slicer Engine -> G-code"]
    STUDIO["Web Studio :8084"] <--> API["REST API (/api/*)"]
    CORE <--> API
    CORE <--> MCP["MCP stdio server (9 tools)"]
```

## What It Does

`badge3d-coin-generator` synthesizes watertight 2-manifold triangle meshes for commemorative medallions, challenge coins, bullion proofs, and hex/octagon badges without external CAD or C++ runtime dependencies. It computes exact mesh volume (`mm³` / `cm³`), precious-metal casting weights (24k Gold, 18k Gold, Sterling Silver, C932 Bronze, Grade-5 Titanium, Platinum), and exports Binary STL, ASCII STL, Wavefront OBJ/MTL, glTF 2.0 / GLB, and RepRap/Marlin G-code.

- **Parametric relief and SVG heightmaps**: 10 procedural generators (`wreath`, `star`, `cross`, `sunburst`, `hex_grid`, `shield`, `roman_head`, `skull`, `concentric`, `smooth`) plus `SVGRasterizer` for custom obverse/reverse displacement maps.
- **Edge milling and security stamps**: sinusoidal, trapezoidal, and square-notch reeding, segmented reeding sectors, cylindrical rim inscriptions (`incuse` or `raised`), and SHA-256 hash-derived groove patterns.
- **Slicer engine**: layer plane intersection, rectilinear/grid/concentric/triangle infill, overhang analysis, filament mass estimates (`PLA`, `PETG`, `ABS`, `Resin`).
- **Dual interface**: Three.js WebGL workstation on `127.0.0.1:8084` (layout tokens follow Google Material 3) and a stdio Model Context Protocol server with 9 registered tools.
- **Shareable design deep links**: `Copy Shareable Design Link` serializes preset, shape, dimensions, inscriptions, and metal into a `?preset=&shape=&radius=&...&metal=` URL; opening it replays the design (unknown values ignored, numerics clamped to slider ranges).

## CLI & API

| Interface | Command / Route | Purpose |
| --- | --- | --- |
| CLI | `badge3d-coin-generator --help` | Show CLI help |
| CLI | `badge3d-coin-generator --status --json` | JSON service status |
| CLI | `badge3d-coin-generator presets --json` | List coin presets as JSON |
| CLI | `badge3d-coin-generator generate --preset commemorative_gold --edge-inscription "NULLAI SOVEREIGN MINT" --security-stamp "SERIAL-2026-001" -o gold_medallion.stl` | Binary STL with inscription and SHA-256 grooves |
| CLI | `badge3d-coin-generator generate -r 20.0 -t 3.2 --pattern hex_grid -f obj -o hex_coin.obj` | Wavefront OBJ + MTL export |
| CLI | `badge3d-coin-generator slice --preset challenge_coin --layer-height 0.16 --infill-density 0.25 --filament pla -o coin.gcode --json` | Slice to Marlin/RepRap G-code |
| CLI | `badge3d-coin-generator edge --inscription "LIBERTY" --stamp "MINT-SEED-42" --json` | Edge milling and stamp checksum |
| CLI | `badge3d-coin-generator serve --host 127.0.0.1 --port 8084 --no-browser` | Launch HTTP server on `127.0.0.1:8084` |
| CLI | `badge3d-coin-generator diagnostics` / `badge3d-coin-generator test` | Toolchain diagnostics and self-verification |
| CLI | `badge3d-coin-generator mcp` | Run Model Context Protocol server over stdio |
| CLI | `badge3d-coin-generator-tui` / `--json` | Terminal telemetry and `:8084/api/health` probe |
| API | `GET / HEAD /health`, `/api/health` | Service health and version (`2.8.0`) |
| API | `GET /api/presets` | Studio + CLI preset catalog and dimensions |
| API | `GET /api/stats` | Volume (`cm³`/`mm³`), metal masses, slicing estimates |
| API | `GET / POST /api/slice-gcode` | Slice geometry to layers or `.gcode` (`format: "gcode"`) |
| API | `POST /api/generate` | Generate 2-manifold mesh and topology statistics |
| API | `POST /api/export-stl` | IEEE-754 little-endian Binary STL download |
| API | `POST /api/export-obj` | Wavefront OBJ download |
| API | `POST /api/export-glb` / `POST /api/export-gltf` | Binary glTF 2.0 (`.glb`) / JSON glTF 2.0 (`.gltf`) download |
| API | `POST /api/edge/profile` | Rim reeding, inscription, and stamp summary |
| API | `POST /api/edge/crypto-stamp` | SHA-256 rim tooth depths and parity checksum |
| API | `POST /api/edge/inscribe` | Cylindrical text unwrap metrics |

MCP tools (9, over stdio for Claude Desktop, Cursor, Windsurf, ZothOS agents): `coin_generate`, `coin_export_stl`, `coin_export_obj`, `coin_presets` (`commemorative_gold`, `cyberpunk_hex`, `antique_roman`, `military_challenge`, `sovereign_silver`), `coin_slice_gcode`, `coin_generate_edge_profile`, `coin_stamp_crypto_hash`, `coin_inscribe_edge_text`, `coin_diagnostics`.

Node wrapper (`bin/badge3d.js`, exposed as `badge3d` per `package.json`): `node bin/badge3d.js web` starts the studio; `node bin/badge3d.js <args>` forwards to `python3 -m badge3d_coin_generator.cli`; `npm run web`, `npm run cli`, `npm run desktop` (`electron .`), `npm test` (`pytest tests/`).

Security model (`v2.8.0`): loopback `Host` allowlist (`127.0.0.1`, `localhost`, `[::1]`) with exact-match `Origin` allowlist and `Vary: Origin`; canonicalized `public_root` containment rejecting `..`, `%2e%2e`, null bytes, and symlink escapes (`403`); `1 MiB` body cap (`413`), strict JSON validation (`400`), finite numeric bounds, SVG sanitization (rejects `<!DOCTYPE`, `<!ENTITY`, `<script>`, `on*=` handlers, non-`<svg>` roots), confined MCP export paths (`BADGE3D_EXPORT_DIR` / working / temp dirs); self-hosted Three.js + OrbitControls under `public/vendor/` with no external CDN scripts or fonts.

<details>
<summary>Repository tree</summary>

```text
badge3d-coin-generator/
├── server.py                             # Standalone server launcher (127.0.0.1:8084)
├── bin/badge3d.js                        # Unified Node/ZothOS CLI & desktop wrapper
├── src/badge3d_coin_generator/
│   ├── __init__.py                       # CoinGenerator API & 5 standard coin presets
│   ├── mesh_engine.py                    # Watertight 2-manifold radial & Cartesian mesh builder
│   ├── svg_rasterizer.py                 # SVG path parser & bilinear heightmap synthesizer
│   ├── edge_milling.py                   # Rim reeding, inscriptions & SHA-256 groove stamps
│   ├── exporters.py                      # Binary/ASCII STL, OBJ/MTL, glTF 2.0 & GLB writers
│   ├── slicer_engine.py                  # Layer slicer, infill generator & G-code compiler
│   ├── ui_server.py                      # ThreadingHTTPServer REST API (:8084)
│   ├── mcp_server.py                     # MCP 2024-11-05 stdio JSON-RPC 2.0 server (9 tools)
│   └── cli.py                            # Multi-subcommand CLI entry point
├── public/                               # Three.js WebGL interactive coin studio
└── tests/                                # Pytest unit & HTTP/MCP integration suite
```

</details>

## Testing & Verification

```bash
python3 -m pytest -q
PYTHONPATH=src python3 -m badge3d_coin_generator.cli --status --json
PYTHONPATH=src python3 -m badge3d_coin_generator.cli test
```

## Support

Badge3D Coin Generator is free and open-source with no paywalls or feature gates. Optional support:

- [Buy Us a Coffee (Stripe)](https://buy.stripe.com/3cIfZg27PdKo2D64Ocfw40X)
- Solana Tip Address: `GG2eQbVh8ut1BK6j1A2tz7pSySdLpD38BgyEhGcxdXoK` (`solana:GG2eQbVh8ut1BK6j1A2tz7pSySdLpD38BgyEhGcxdXoK`)

- **Version**: `2.8.0`
- **Local Workstation Port**: `127.0.0.1:8084`
- **Zoth Studio Dossier**: [https://zoth.nullai.tech/tools/badge3d-coin-generator](https://zoth.nullai.tech/tools/badge3d-coin-generator)
- **Author**: Neal Frazier Tech ([@1nc0gn30](https://github.com/1nc0gn30)) · [NullAI Platform](https://nullai.tech)

## License

Released under the [MIT License](LICENSE). Engineered by **Neal Frazier Tech** ([@1nc0gn30](https://github.com/1nc0gn30)) • [NullAI Platform](https://nullai.tech).
