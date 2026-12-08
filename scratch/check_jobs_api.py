import urllib.request, json, time

t0 = time.time()
with urllib.request.urlopen('https://ats.people-prime.com/api/public/jobs/?page_size=1000', timeout=15) as r:
    raw = r.read().decode('utf-8', 'ignore')
dt = time.time() - t0
data = json.loads(raw)
print(f"Time: {dt:.2f}s, Bytes: {len(raw)}, Count: {data.get('count')}, Next: {data.get('next')}, Results len: {len(data.get('results', []))}")
if data.get('results'):
    print('Result keys:', list(data['results'][0].keys()))
