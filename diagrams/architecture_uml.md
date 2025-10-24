# Architecture (Text UML)

## Components
- MCU: DMA/ISR preprocessing, packetizer (seq, device_time_ns), transport (UART/BLE)
- Host Rust Service: /ingest endpoint, metrics exporter, log writer
- Tools: record/replay, metrics
- Dashboard: Prometheus/Grafana (not included)

## Sequence (simplified)
Device -> Host: Frame(seq, device_time_ns, emg[], imu?) every 10ms
Host: timestamp, validate order, export metrics, append log
Tools: replay logs into host for deterministic debugging
