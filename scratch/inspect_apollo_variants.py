import os, re

patterns = set()
files_with_multiline = []
for root, dirs, files in os.walk('.'):
    dirs[:] = [d for d in dirs if d not in ('.git', 'scratch', 'node_modules')]
    for f in files:
        if not f.endswith('.html'): continue
        path = os.path.join(root, f)
        with open(path, 'r', encoding='utf-8', errors='ignore') as fp:
            c = fp.read()
        for m in re.finditer(r'<script[^>]*>.*?initApollo.*?</script>', c, re.DOTALL):
            patterns.add(m.group(0))
            if '\n' in m.group(0):
                files_with_multiline.append((path, m.group(0)))

print(f"Distinct script block variations: {len(patterns)}")
for idx, p in enumerate(patterns):
    print(f"--- Variant {idx+1} ---")
    print(repr(p))
