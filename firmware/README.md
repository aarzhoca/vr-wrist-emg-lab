# Firmware (placeholder)

Place MCU firmware here. Expected responsibilities:
- Configure ADC DMA for EMG and IMU burst capture.
- Apply fixed-point preprocessing (DC removal, notch, band-pass).
- Pack frames with device-side timestamp and sequence number.
- Stream over UART or BLE (GATT notify) with back-pressure awareness.

> Provide a small `README` describing pin maps, clocks, and sampling rates.
