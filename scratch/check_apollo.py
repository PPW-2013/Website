import os, glob, re

html_files = []
for root, dirs, files in os.walk('.'):
    # skip .git or scratch or node_modules if any
    dirs[:] = [d for d in dirs if d not in ('.git', 'scratch', 'node_modules')]
    for f in files:
        if f.endswith('.html'):
            html_files.append(os.path.join(root, f))

html_files.sort()
print(f"Total HTML files: {len(html_files)}")

with_apollo = []
without_apollo = []
app_ids = {}
has_head_close = []
no_head_close = []

for path in html_files:
    with open(path, 'r', encoding='utf-8', errors='ignore') as fp:
        content = fp.read()
    has_head = '</head>' in content.lower()
    if has_head:
        has_head_close.append(path)
    else:
        no_head_close.append(path)
    if 'apollo' in content.lower() or 'initApollo' in content:
        with_apollo.append(path)
        m = re.findall(r'appId\s*:\s*["\']([^"\']+)["\']', content)
        for aid in m:
            app_ids.setdefault(aid, []).append(path)
    else:
        without_apollo.append(path)

print(f"Files with </head>: {len(has_head_close)}, without </head>: {no_head_close}")
print(f"Files WITH apollo: {len(with_apollo)}")
for aid, paths in app_ids.items():
    print(f"  appId={aid}: {len(paths)} files")
print(f"Files WITHOUT apollo ({len(without_apollo)}):")
for p in without_apollo:
    print(" ", p)
