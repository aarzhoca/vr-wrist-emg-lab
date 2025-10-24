---
title: VR Wrist EMG Interface & System Lab — Hobby Project
date: 2025-10-23
tags: [vr, emg, embedded, rust, systems, hil]
---

I’ve been exploring wrist EMG as an input path for VR/AR. This post shares a small, reproducible pipeline:
EMG AFE → MCU with DMA/ISR preprocessing → Linux SBC **Rust** service → record→analyze→replay tools → metrics dashboards.

The goal isn’t a SOTA classifier; it’s **system engineering**: clear interfaces (UML/ICDs), timing budgets, and testability.
**Repo:** https://github.com/aarzhoca/vr-wrist-emg-lab

### What’s included
- A host Rust service exposing `/ingest` and Prometheus `/metrics`
- Record/replay Python tools for deterministic debugging
- Text UML and ICD notes to keep HW/FW/ML aligned

### Next steps
- Swap in your board’s firmware and real EMG/IMU data
- Add BLE transport and headset overlay
- Publish latency/jitter dashboards
