import os, re

for root, dirs, files in os.walk('.'):
    dirs[:] = [d for d in dirs if d not in ('.git', 'scratch', 'node_modules')]
    for f in files:
        if not f.endswith('.html'): continue
        path = os.path.join(root, f)
        with open(path, 'r', encoding='utf-8', errors='ignore') as fp:
            c = fp.read()
        matches = re.findall(r'<script[^>]*>[^<]*initApollo[^<]*</script>', c, re.DOTALL)
        if 'initApollo' in c and len(matches) != 1:
            print("UNEXPECTED match count:", path, len(matches))
        for m in matches:
            if 'gtag' in m:
                print("COMBINED WITH GTAG:", path)
print("Audit done.")
