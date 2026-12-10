import os, re

EXACT_SCRIPT = '<script>function initApollo(){var n=Math.random().toString(36).substring(7),o=document.createElement("script"); o.src="https://assets.apollo.io/micro/website-tracker/tracker.iife.js?nocache="+n,o.async=!0,o.defer=!0, o.onload=function(){window.trackingFunctions.onLoad({appId:"6633153eeb476906af916bcc"})}, document.head.appendChild(o)}initApollo();</script>'

bad = []
checked = 0
for root, dirs, files in os.walk('.'):
    dirs[:] = [d for d in dirs if d not in ('.git', 'scratch', 'node_modules')]
    for f in sorted(files):
        if not f.endswith('.html'):
            continue
        p = os.path.join(root, f)
        with open(p, 'r', encoding='utf-8', errors='ignore') as fp:
            c = fp.read()
        if 'http-equiv="refresh"' in c and len(c) < 1000:
            continue
        checked += 1
        if (
            c.count('function initApollo()') != 1
            or c.count('initApollo') != 2
            or c.count('assets.apollo.io') != 1
            or '6a9f8fbd28060b00149b77be' in c
            or EXACT_SCRIPT not in c
            or not re.search(re.escape(EXACT_SCRIPT) + r'\s*</head>', c, re.IGNORECASE)
        ):
            bad.append(p)

print(f"Verified {checked} HTML files. Failures: {bad}")
assert not bad
print("ALL CHECKS PASSED!")
