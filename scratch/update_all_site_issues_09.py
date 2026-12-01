import os
import re

all_issues_meta = [
    ('09', '16 – 30 Nov 2026', True),
    ('08', '9 – 15 Nov 2026', False),
    ('07', '2 – 8 Nov 2026', False),
    ('06', '26 Oct – 1 Nov 2026', False),
    ('05', '19 – 25 Oct 2026', False),
    ('04', '12 – 18 Oct 2026', False),
    ('03', '5 – 11 Oct 2026', False),
    ('02', '29 Sep – 4 Oct 2026', False),
]

for filename, current_num in [
    ('ai-newsletter-issue-09.html', '09'),
    ('ai-newsletter-issue-08.html', '08'),
    ('ai-newsletter-issue-07.html', '07'),
    ('ai-newsletter-issue-06.html', '06'),
    ('ai-newsletter-issue-05.html', '05'),
    ('ai-newsletter-issue-04.html', '04'),
    ('ai-newsletter-issue-03.html', '03'),
    ('ai-newsletter-issue-02.html', '02'),
]:
    if not os.path.exists(filename):
        continue

    with open(filename, 'r', encoding='utf-8') as f:
        content = f.read()

    # Build new switcher
    switcher_links = []
    for num, _, _ in all_issues_meta:
        if num == current_num:
            label = f"Issue {num} (Current)" if num == '09' else f"Issue {num}"
            switcher_links.append(f'        <span class="issue-btn active">{label}</span>')
        else:
            switcher_links.append(f'        <a href="ai-newsletter-issue-{num}.html" class="issue-btn">Issue {num}</a>')

    new_switcher = '      <div class="issue-switcher">\n' + '\n'.join(switcher_links) + '\n      </div>'

    # Build new banner
    banner_links = []
    for num, dates, is_latest in all_issues_meta:
        active_cls = ' active' if num == current_num else ''
        latest_str = ' (Latest)' if is_latest else ''
        banner_links.append(f"""        <a href="ai-newsletter-issue-{num}.html" class="issues-nav-pill{active_cls}">
          <strong>Issue {num}</strong> · {dates}{latest_str}
        </a>""")

    new_banner = '      <div class="issues-nav-left">\n        <span class="issues-nav-label">ARCHIVE / ISSUES:</span>\n' + '\n'.join(banner_links) + '\n      </div>'

    content = re.sub(r'<div class="issue-switcher">.*?</div>', new_switcher, content, flags=re.DOTALL)
    content = re.sub(r'<div class="issues-nav-left">.*?</div>', new_banner, content, flags=re.DOTALL)

    with open(filename, 'w', encoding='utf-8') as f:
        f.write(content)

    print(f"Updated switcher & banner in {filename}")

# Update site pages navigation links
site_pages = [
    'ai-ml-model-development.html',
    'ai-ml-talent-services.html',
    'ai-model-training.html',
    'aiml-engineering-mlops.html',
    'aiml-tech-services.html',
    'enterprise-ai-agents.html'
]

for fname in site_pages:
    if os.path.exists(fname):
        with open(fname, 'r', encoding='utf-8') as f:
            c = f.read()
        if 'ai-newsletter-issue-08.html' in c:
            c = c.replace('ai-newsletter-issue-08.html', 'ai-newsletter-issue-09.html')
            with open(fname, 'w', encoding='utf-8') as f:
                f.write(c)
            print(f"Updated navbar newsletter link in {fname}")
