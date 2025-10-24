# VR Wrist EMG Interface & System Lab (Hobby)

Minimal, reproducible **EMG + IMU** pipeline for VR/AR prototyping:
EMG AFE → MCU (DMA/ISR fixed‑point preproc) → **Linux SBC Rust service** → BLE/Wi‑Fi streaming → dashboards (latency, packet loss, classifier confidence).

> Goal: demonstrate **system engineering** across electrical, ML, firmware, audio/haptics, sensors, wireless, and display/optical hooks with **record→analyze→replay** and **HIL** automation.

## Features
- **Host Rust service** to ingest EMG/IMU frames, timestamp with monotonic clock, and expose metrics HTTP endpoint.
- **Record & replay** Python tools to create deterministic reproductions of edge cases.
- **Metrics** scripts to compute p50/p95/p99 latency and jitter from logs (CSV).
- **UML/ICDs** (text-based) describing interfaces and timing budgets.

> NOTE: This repo is a scaffold. Drop in your board‑specific EMG/IMU firmware and transport (UART/BLE/TCP).

## Quick start
```bash
# Host service (Rust)
cd host_rust_service
cargo run

# Record a run (Python 3.10+)
python tools/record_replay/record.py --port /dev/ttyUSB0 --outfile data/run1.bin

# Replay and compute metrics
python tools/record_replay/replay.py --infile data/run1.bin --endpoint http://localhost:9090/ingest
python tools/metrics/metrics.py data/run1.csv
```
