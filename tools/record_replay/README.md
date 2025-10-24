# Record/Replay tools

- `record.py` reads frames from a serial port (e.g., UART) or BLE proxy and writes a binary log.
- `replay.py` replays the captured frames to the host Rust service /ingest endpoint.
