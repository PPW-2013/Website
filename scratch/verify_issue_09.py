import re
import os

with open('ai-newsletter-issue-09.html', 'r', encoding='utf-8') as f:
    c = f.read()

print('File size:', len(c))
for p in range(1, 7):
    assert f'id="page-{p}"' in c, f'Missing page-{p}'
    print(f'Page {p} found')

links = re.findall(r'href=["\']([^"\']+)["\']', c)
external_links = [l for l in links if l.startswith('http')]
print(f'Total links: {len(links)}, External links: {len(external_links)}')

assert 'assets/newsletters/issue-09-cartoon-exact.png' in c
assert os.path.exists('assets/newsletters/issue-09-cartoon-exact.png')
print('Cartoon image verified!')

assert 'assets/the-ai-leadership-brief-issue-09.pdf' in c
assert os.path.exists('assets/the-ai-leadership-brief-issue-09.pdf')
print('Original PDF verified!')

with open('ai-newsletter.html', 'r', encoding='utf-8') as f:
    assert 'ai-newsletter-issue-09.html' in f.read()
print('ai-newsletter.html redirect verified!')

print('\nALL VALIDATIONS PASSED FOR ISSUE 09!')
