import argparse, time, struct, sys, os, csv, json
import datetime as dt
# Minimal stub: generate synthetic frames at ~100 Hz to demo pipeline
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--outfile', required=True)
    args = ap.parse_args()
    os.makedirs(os.path.dirname(args.outfile), exist_ok=True)
    with open(args.outfile, 'wb') as f:
        start = time.monotonic_ns()
        for seq in range(1000):
            host_ns = time.monotonic_ns()
            device_ns = host_ns - 5_000_000  # pretend 5ms earlier on device
            emg = [0]*32
            imu = [0.0]*6
            rec = {'seq': seq, 'device_time_ns': device_ns, 'host_time_ns': host_ns, 'emg': emg, 'imu': imu}
            blob = (json.dumps(rec)+'\n').encode('utf-8')
            f.write(blob)
            time.sleep(0.01)
    print('wrote', args.outfile)
if __name__ == '__main__':
    main()
