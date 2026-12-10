import os, re

EXACT_SCRIPT = '<script>function initApollo(){var n=Math.random().toString(36).substring(7),o=document.createElement("script"); o.src="https://assets.apollo.io/micro/website-tracker/tracker.iife.js?nocache="+n,o.async=!0,o.defer=!0, o.onload=function(){window.trackingFunctions.onLoad({appId:"6633153eeb476906af916bcc"})}, document.head.appendChild(o)}initApollo();</script>'

updated_files = []
skipped_redirects = []

for root, dirs, files in os.walk('.'):
    dirs[:] = [d for d in dirs if d not in ('.git', 'scratch', 'node_modules')]
    for f in sorted(files):
        if not f.endswith('.html'):
            continue
        path = os.path.join(root, f)
        with open(path, 'r', encoding='utf-8', errors='ignore') as fp:
            content = fp.read()

        # Skip pure meta-refresh redirect stub files
        if 'http-equiv="refresh"' in content and len(content) < 1000:
            skipped_redirects.append(path)
            continue

        # Remove any existing initApollo script block
        new_content = re.sub(
            r'[ \t]*<script[^>]*>[^<]*initApollo[^<]*</script>\r?\n?',
            '',
            content,
            flags=re.DOTALL
        )

        # Insert EXACT_SCRIPT right before </head>
        if '</head>' in new_content:
            new_content = new_content.replace('</head>', f'  {EXACT_SCRIPT}\n</head>', 1)
        elif '</HEAD>' in new_content:
            new_content = new_content.replace('</HEAD>', f'  {EXACT_SCRIPT}\n</HEAD>', 1)
        else:
            raise ValueError(f"No </head> found in {path}")

        with open(path, 'w', encoding='utf-8') as fp:
            fp.write(new_content)
        updated_files.append(path)

print(f"Updated {len(updated_files)} HTML files.")
print(f"Skipped {len(skipped_redirects)} redirect stub files: {skipped_redirects}")

# Verification pass
old_id_remaining = []
missing_new_script = []
multiple_apollo = []
not_before_head = []

for path in updated_files:
    with open(path, 'r', encoding='utf-8') as fp:
        c = fp.read()
    if '6a9f8fbd28060b00149b77be' in c:
        old_id_remaining.append(path)
    if EXACT_SCRIPT not in c:
        missing_new_script.append(path)
    if c.count('initApollo') != 1:
        multiple_apollo.append((path, c.count('initApollo')))
    if not re.search(re.escape(EXACT_SCRIPT) + r'\s*</head>', c, re.IGNORECASE):
        not_before_head.append(path)

print("Verification:")
print("  Old appId remaining:", old_id_remaining)
print("  Missing exact script:", missing_new_script)
print("  Multiple initApollo:", multiple_apollo)
print("  Not right before </head>:", not_before_head)

assert not old_id_remaining
assert not missing_new_script
assert not multiple_apollo
assert not not_before_head
print("ALL CHECKS PASSED!")
