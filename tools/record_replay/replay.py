import argparse, json, requests, time
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--infile', required=True)
    ap.add_argument('--endpoint', default='http://localhost:9090/ingest')
    args = ap.parse_args()
    with open(args.infile, 'rb') as f:
        for line in f:
            payload = json.loads(line.decode('utf-8'))
            requests.post(args.endpoint, json=payload, timeout=2.0)
    print('replayed', args.infile)
if __name__ == '__main__':
    main()
