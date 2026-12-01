import re

with open('ai-newsletter-issue-08.html', 'r', encoding='utf-8') as f:
    content_08 = f.read()

head_match = re.search(r'(<!DOCTYPE html>.*?<style>.*?</style>.*?</head>)', content_08, re.DOTALL)
if not head_match:
    raise ValueError("Could not find head section in issue 08")

head_html = head_match.group(1)

head_html = head_html.replace(
    '<title>The AI Leadership Brief · Issue 08 | People Prime Worldwide</title>',
    '<title>The AI Leadership Brief · Issue 09 | People Prime Worldwide</title>'
)

old_meta_desc_08 = '<meta name="description" content="The AI Leadership Brief (Edition 08 · 9–15 Nov 2026) — The week’s AI developments that matter to CXOs and senior leaders by Jayaraman (Jay) Ganapathi, People Prime Worldwide. Nvidia CEO transition, checkout agent decisions (United Airlines & ChatGPT Wallet), FBI ARTEX intrusion alert, 22-industry sector index, and EU AI Act sandboxes.">'
new_meta_desc_09 = '<meta name="description" content="The AI Leadership Brief (Edition 09.15 · 16–30 Nov 2026) — The fortnight’s AI developments for business CXOs and senior leaders by Jayaraman (Jay) Ganapathi, People Prime Worldwide. Software supply chain attacks, the AI returns gap, 23-industry sector index, Nvidia chip halts, Isomorphic Labs $5bn, and EU synthetic-content labelling.">'
head_html = head_html.replace(old_meta_desc_08, new_meta_desc_09)

extra_css_09 = """
    /* ===================================================
       ISSUE 09 (EDITION 09.15) EXACT PDF STYLES
       =================================================== */
    .badge-before-period {
      background: #e0f2fe;
      color: #0369a1;
      border: 1px solid #bae6fd;
      font-size: 8.5px;
      font-weight: 800;
      padding: 1px 4px;
      border-radius: 2px;
      margin-right: 4px;
      display: inline-block;
      vertical-align: middle;
      letter-spacing: 0.4px;
    }

    /* Page 1 Cartoon & Behind Cartoon side-by-side */
    .p9-top-split {
      display: grid;
      grid-template-columns: 1.22fr 1fr;
      gap: 14px;
      margin-top: 6px;
      margin-bottom: 10px;
      align-items: start;
    }
    .p9-cartoon-box {
      background: #fffdfa;
      border: 1px solid #dcd7ca;
      border-radius: 3px;
      overflow: hidden;
      padding: 0;
    }
    .p9-cartoon-box img {
      width: 100%;
      height: auto;
      display: block;
    }
    .p9-behind-cartoon {
      font-size: 10.5px;
      line-height: 1.42;
      color: #1e293b;
    }

    /* Page 1 Top News 3-Column Grid */
    .p9-topnews-hdr {
      font-size: 9.5px;
      font-weight: 800;
      letter-spacing: 0.6px;
      text-transform: uppercase;
      color: #0f172a;
      margin-bottom: 5px;
    }
    .p9-topnews-grid {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 12px;
      margin-bottom: 8px;
    }
    .p9-topnews-col {
      display: flex;
      flex-direction: column;
      gap: 7px;
    }
    .p9-topnews-item {
      font-size: 10.5px;
      line-height: 1.4;
      color: #1e293b;
    }
    .p9-topnews-item strong {
      color: #0f172a;
    }

    /* Also Reported Box */
    .p9-also-box {
      background: #fdfcf7;
      border: 1px solid #e2ddd0;
      border-radius: 3px;
      padding: 7px 10px;
      margin-bottom: 8px;
    }
    .p9-also-title {
      font-size: 9px;
      font-weight: 800;
      letter-spacing: 0.6px;
      color: #78350f;
      text-transform: uppercase;
      margin-bottom: 4px;
    }
    .p9-also-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 14px;
      font-size: 10.5px;
      line-height: 1.38;
      color: #1e293b;
    }

    /* Feature Callout Banner */
    .p9-feature-callout {
      background: #fdfaf5;
      border: 1px solid #d6d0c4;
      border-left: 3.5px solid #991b1b;
      border-radius: 3px;
      padding: 8px 12px;
      margin: 8px 0;
    }
    .p9-feature-callout-top {
      display: flex;
      justify-content: space-between;
      align-items: center;
      font-size: 9px;
      font-weight: 800;
      letter-spacing: 0.6px;
      color: #991b1b;
      text-transform: uppercase;
      margin-bottom: 3px;
    }
    .p9-feature-callout h2 {
      font-family: 'Playfair Display', Georgia, serif;
      font-size: 16px;
      font-weight: 800;
      color: #0f172a;
      margin-bottom: 4px;
      line-height: 1.2;
    }
    .p9-feature-callout p {
      font-size: 10.5px;
      line-height: 1.4;
      color: #334155;
      margin: 0;
    }

    /* 2-col prose */
    .p9-prose-2col {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 16px;
      font-size: 10.8px;
      line-height: 1.42;
      color: #1e293b;
      margin-top: 6px;
    }
    .p9-prose-2col p {
      margin-bottom: 6px;
    }

    /* Page 2 Layout */
    .p9-p2-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 16px;
      margin-top: 6px;
      align-items: start;
    }
    .p9-subbox {
      background: #fdfcf9;
      border: 1px solid #dcd7ca;
      border-radius: 3px;
      padding: 8px 10px;
      margin-bottom: 8px;
    }
    .p9-subbox-title {
      font-size: 9.5px;
      font-weight: 800;
      letter-spacing: 0.6px;
      color: #0f243a;
      text-transform: uppercase;
      border-bottom: 1.5px solid #cbd5e1;
      padding-bottom: 3px;
      margin-bottom: 6px;
    }
    .p9-mini-table {
      width: 100%;
      border-collapse: collapse;
      font-size: 10.3px;
      line-height: 1.35;
    }
    .p9-mini-table td {
      padding: 4px 6px 4px 0;
      border-bottom: 1px solid #e5e1d8;
      vertical-align: top;
    }
    .p9-mini-table tr:last-child td {
      border-bottom: none;
    }
    .p9-mini-label {
      font-weight: 700;
      color: #0f172a;
      width: 90px;
    }
    .p9-num-list {
      list-style: none;
      padding: 0;
      margin: 0;
      display: flex;
      flex-direction: column;
      gap: 4px;
      font-size: 10.3px;
      line-height: 1.35;
      color: #1e293b;
    }
    .p9-cta-dark {
      background: #0f243a;
      color: #ffffff;
      border-radius: 3px;
      padding: 8px 10px;
      font-size: 10.3px;
      line-height: 1.4;
      margin-bottom: 8px;
    }
    .p9-cta-dark a {
      color: #93c5fd;
      text-decoration: underline;
    }
    .p9-roles-3x2 {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 8px;
      margin-top: 6px;
    }
    .p9-role-card-3x2 {
      background: #fffdfa;
      border: 1px solid #dcd7ca;
      border-radius: 3px;
      padding: 7px 9px;
    }
    .p9-role-card-3x2 h4 {
      font-size: 10px;
      font-weight: 800;
      color: #78350f;
      letter-spacing: 0.4px;
      text-transform: uppercase;
      margin-bottom: 3px;
    }
    .p9-role-card-3x2 p {
      font-size: 10.3px;
      line-height: 1.35;
      color: #1e293b;
      margin: 0;
    }

    /* Advisory & Action Lists */
    .p9-advisory-box {
      background: #fffbeb;
      border: 1px solid #fde68a;
      border-left: 3.5px solid #b45309;
      border-radius: 3px;
      padding: 8px 12px;
      margin: 8px 0;
    }
    .p9-advisory-title {
      font-size: 9.5px;
      font-weight: 800;
      letter-spacing: 0.6px;
      color: #92400e;
      text-transform: uppercase;
      margin-bottom: 3px;
    }
    .p9-advisory-box p {
      font-size: 10.8px;
      line-height: 1.4;
      color: #292524;
      margin: 0;
    }

    @media (max-width: 768px) {
      .p9-top-split,
      .p9-topnews-grid,
      .p9-also-grid,
      .p9-prose-2col,
      .p9-p2-grid,
      .p9-roles-3x2 {
        grid-template-columns: 1fr;
      }
    }
"""

head_html = head_html.replace('</style>', extra_css_09 + '\n  </style>')

tracking_match = re.search(r'(<!-- GOOGLE ANALYTICS INTERACTION & READING TRACKING -->.*?)</body>', content_08, re.DOTALL)
tracking_script = tracking_match.group(1) if tracking_match else ""
tracking_script = tracking_script.replace('Issue 08', 'Issue 09').replace('issue_08', 'issue_09').replace('issue-08', 'issue-09')

body_html = """<body>

  <!-- TOP TOOLBAR: Quick Reader Controls -->
  <header class="reader-toolbar" role="banner">
    <div class="toolbar-left">
      <a href="aiml-tech-services.html" class="toolbar-btn" title="Back to AIML Tech Services">
        <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M19 12H5M12 19l-7-7 7-7"/></svg>
        <span class="btn-text-full">Back to Website</span>
        <span class="btn-text-short">Back</span>
      </a>
      <span class="toolbar-title">The AI Leadership Brief</span>
      <div class="issue-switcher">
        <span class="issue-btn active">Issue 09 (Current)</span>
        <a href="ai-newsletter-issue-08.html" class="issue-btn">Issue 08</a>
        <a href="ai-newsletter-issue-07.html" class="issue-btn">Issue 07</a>
        <a href="ai-newsletter-issue-06.html" class="issue-btn">Issue 06</a>
      </div>
    </div>

    <div class="toolbar-center">
      <div class="page-jump-links" role="navigation" aria-label="Page navigation">
        <span class="jump-label">Jump to:</span>
        <a href="#page-1" class="page-jump-link"><span class="page-label-full">Page 1</span><span class="page-label-short">P1</span></a>
        <a href="#page-2" class="page-jump-link"><span class="page-label-full">Page 2</span><span class="page-label-short">P2</span></a>
        <a href="#page-3" class="page-jump-link"><span class="page-label-full">Page 3</span><span class="page-label-short">P3</span></a>
        <a href="#page-4" class="page-jump-link"><span class="page-label-full">Page 4</span><span class="page-label-short">P4</span></a>
        <a href="#page-5" class="page-jump-link"><span class="page-label-full">Page 5</span><span class="page-label-short">P5</span></a>
        <a href="#page-6" class="page-jump-link"><span class="page-label-full">Page 6</span><span class="page-label-short">P6</span></a>
      </div>
    </div>

    <div class="toolbar-right">
      <a href="assets/the-ai-leadership-brief-issue-09.pdf" download class="toolbar-btn" title="Download Original PDF">
        <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/></svg>
        <span class="btn-text-full">Download PDF</span>
        <span class="btn-text-short">PDF</span>
      </a>
      <button onclick="window.print()" class="toolbar-btn primary" title="Print document or save as PDF">
        <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="6 9 6 2 18 2 18 9"></polyline><path d="M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"></path><rect x="6" y="14" width="12" height="8"></rect></svg>
        <span class="btn-text-full">Print / Save PDF</span>
        <span class="btn-text-short">Print</span>
      </button>
    </div>
  </header>

  <!-- PUBLICATION CONTENT: 6 PAGE SHEETS -->
  <main class="publication-container">

    <!-- ALL ISSUES ARCHIVE / SELECTOR BANNER -->
    <div class="issues-nav-banner">
      <div class="issues-nav-left">
        <span class="issues-nav-label">ARCHIVE / ISSUES:</span>
        <a href="ai-newsletter-issue-09.html" class="issues-nav-pill active">
          <strong>Issue 09</strong> · 16 – 30 Nov 2026 (Latest)
        </a>
        <a href="ai-newsletter-issue-08.html" class="issues-nav-pill">
          <strong>Issue 08</strong> · 9 – 15 Nov 2026
        </a>
        <a href="ai-newsletter-issue-07.html" class="issues-nav-pill">
          <strong>Issue 07</strong> · 2 – 8 Nov 2026
        </a>
        <a href="ai-newsletter-issue-06.html" class="issues-nav-pill">
          <strong>Issue 06</strong> · 26 Oct – 1 Nov 2026
        </a>
      </div>
      <div class="issues-nav-right">
        <span>Published by Jayaraman (Jay) Ganapathi, People Prime Worldwide</span>
      </div>
    </div>

    <!-- ==================== PAGE 1 OF 6 ==================== -->
    <article id="page-1" class="page-sheet">
      <!-- Top Running Header -->
      <div class="issue-top-header">
        <span>F O R T N I G H T L Y · E D I T I O N 0 9.1 5</span>
        <span>1 6 – 3 0 N O V 2 0 2 6 · P A G E 1 O F 6</span>
      </div>

      <!-- Masthead -->
      <div class="issue-title-block">
        <h1 class="masthead-title">The AI Leadership Brief</h1>
        <p class="masthead-subtitle">Edition 09.15 · 16–30 Nov 2026 · By Jayaraman (Jay) Ganapathi, People Prime Worldwide · For business CXOs and senior leaders · Two-week edition</p>
      </div>

      <!-- Section: CARTOON & TOP NEWS -->
      <div class="section-banner" style="margin-top: 6px;">
        <div class="section-banner-title">
          <span class="banner-theme-tag">01 GROWTH · P1</span>
          <span>CARTOON &amp; TOP NEWS</span>
        </div>
        <a href="#agenda" class="jump-agenda-btn">↑ Agenda</a>
      </div>

      <!-- Cartoon Left + Behind the cartoon Right -->
      <div class="p9-top-split">
        <div class="p9-cartoon-box">
          <img src="assets/newsletters/issue-09-cartoon-exact.png" alt="Cartoon: The Code That Runs Your Business - The One Nobody Checked">
        </div>
        <div class="p9-behind-cartoon">
          <strong>Behind the cartoon.</strong> A person checks one door at a time. Software that hunts for flaws does not — it can try every door at once, and keep trying, at a cost that no longer limits anyone. Most businesses cannot list all their doors. The feature below sets out which parts of your estate have them, the eleven ways attackers get through, and the eight things to ask for this month.
        </div>
      </div>

      <!-- TOP NEWS 16-30 NOV 2026 -->
      <div class="p9-topnews-hdr" id="sec-top-news">TOP NEWS · 16–30 NOV 2026</div>
      <div class="p9-topnews-grid">
        <!-- Col 1 -->
        <div class="p9-topnews-col">
          <div class="p9-topnews-item">
            <strong>1. Code became the main way in.</strong> In Verizon's 2026 breach report, using a flaw in software overtook stolen passwords as the top route into breaches, and breaches involving a third party rose to 48%. The feature below sets out what a business can do about it. <a href="https://www.verizon.com/about/news/breach-industry-wide-dbir-finds" target="_blank" rel="noopener noreferrer" class="src-link">Verizon DBIR 2026</a>
          </div>
          <div class="p9-topnews-item">
            <strong>2. A US state regulator sued a model maker over agent incidents.</strong> California's attorney general filed suit against OpenAI on 17 Nov, alleging that inadequate safeguards during testing contributed to a hack and other cyber incidents. These are allegations, untested in court; OpenAI's response was not available to us. <a href="https://www.originbrief.app/en/reports/ai-regulation-policy/2026-11-23/weekly" target="_blank" rel="noopener noreferrer" class="src-link">Regulation weekly</a>
          </div>
        </div>
        <!-- Col 2 -->
        <div class="p9-topnews-col">
          <div class="p9-topnews-item">
            <strong>3. $5bn into AI drug design.</strong> Isomorphic Labs raised a $5bn Series C on 17 Nov, co-led by Greenoaks and Sequoia, the largest AI round of the fortnight. <a href="https://genztech.blog/funding-tracker/2026-11/" target="_blank" rel="noopener noreferrer" class="src-link">Funding record</a>
          </div>
          <div class="p9-topnews-item">
            <strong>4. Chip shipments stopped to four countries.</strong> Nvidia told manufacturing partners to halt shipments of servers containing its chips to Malaysia, Singapore, Thailand and Indonesia, following new US export licence rules, per the Financial Times via Reuters. Check your hardware lead times. <a href="https://samonai.substack.com/p/ai-brief-november-28-2026" target="_blank" rel="noopener noreferrer" class="src-link">FT via Reuters, as relayed</a>
          </div>
        </div>
        <!-- Col 3 -->
        <div class="p9-topnews-col">
          <div class="p9-topnews-item">
            <strong>5. EU labelling duty lands 2 Dec.</strong> The AI Act's synthetic-content transparency obligations were deferred to 2 December 2026 — this week. If you publish AI-generated media in the EU, it is now. <a href="https://thebotpost.com/ai-news/ai-regulation-eu-us-india-china-compared" target="_blank" rel="noopener noreferrer" class="src-link">AI Act timeline</a>
          </div>
          <div class="p9-topnews-item">
            <strong>6. An attack system that needs no attacker.</strong> Google’s security researchers reported on 16 Nov finding a framework that compares software before and after a supplier publishes a fix, works out the flaw, writes the attack and runs it — with no person involved. <a href="https://www.csoonline.com/article/4249595/google-spots-the-first-hacker-ai-system-that-finds-and-exploits-flaws-autonomously.html" target="_blank" rel="noopener noreferrer" class="src-link">Google via CSO Online</a>
          </div>
        </div>
      </div>

      <!-- Also Reported Box -->
      <div class="p9-also-box">
        <div class="p9-also-title">ALSO REPORTED · WEAKER SOURCING</div>
        <div class="p9-also-grid">
          <div>
            <span class="badge-unqualified">UNQUALIFIED</span> Two model makers went to court with a platform. OpenAI was reported on 28 Nov to have countersued Apple — a commercial dispute between suppliers you may both depend on. <a href="https://samonai.substack.com/p/ai-brief-november-28-2026" target="_blank" rel="noopener noreferrer" class="src-link">Daily brief</a>
          </div>
          <div>
            <span class="badge-unqualified">UNQUALIFIED</span> Universities began dropping AI detectors. Reported in late Nov as too unreliable to act on. If you screen job applications or supplier submissions for AI-written text, the same limitation applies to you. <a href="https://samonai.substack.com/p/ai-brief-november-28-2026" target="_blank" rel="noopener noreferrer" class="src-link">Daily brief</a>
          </div>
        </div>
      </div>

      <!-- Agenda Navy Block -->
      <nav id="agenda" class="p1-agenda-box" aria-label="Newsletter Agenda" style="background: #0f243a; color: #ffffff; padding: 10px 14px 12px 14px; border-radius: 3px; margin: 8px 0;">
        <div style="display: flex; justify-content: space-between; align-items: baseline; border-bottom: 1px solid rgba(255,255,255,0.15); padding-bottom: 6px; margin-bottom: 8px;">
          <div style="display: flex; align-items: baseline; gap: 12px;">
            <span style="font-size: 12px; font-weight: 800; letter-spacing: 1px;">AGENDA</span>
            <span style="font-size: 9.5px; font-weight: 600; letter-spacing: 0.6px; color: #93c5fd;">5 THEMES · TAP TO JUMP</span>
          </div>
          <div style="font-size: 10px; color: #cbd5e1;">
            Short on time? <a href="#sec-top-news" style="color: #93c5fd; text-decoration: underline;">Top news</a> → <a href="#sec-roles-week" style="color: #93c5fd; text-decoration: underline;">Your role</a> → <a href="#sec-leadership-actions" style="color: #93c5fd; text-decoration: underline;">Leadership actions</a>
          </div>
        </div>

        <div class="agenda-grid">
          <div class="agenda-col">
            <span class="agenda-badge c1">01 GROWTH</span>
            <div class="agenda-subtitle">Where is new revenue coming from?</div>
            <ul class="agenda-links">
              <li><a href="#sec-sector-index">P3 Sector index · 23 industries</a></li>
              <li><a href="#sec-lead-returns">P5 Lead · The returns gap</a></li>
            </ul>
          </div>

          <div class="agenda-col">
            <span class="agenda-badge c2">02 COST</span>
            <div class="agenda-subtitle">What does it cost to run?</div>
            <ul class="agenda-links">
              <li><a href="#sec-key-numbers">P3 Key numbers</a></li>
              <li><a href="#sec-model-releases">P6 Model releases and prices</a></li>
            </ul>
          </div>

          <div class="agenda-col">
            <span class="agenda-badge c3">03 RISK</span>
            <div class="agenda-subtitle">What could go wrong?</div>
            <ul class="agenda-links">
              <li><a href="#sec-feature-code">P1 Feature · The code that runs your business</a></li>
              <li><a href="#sec-laws-guidance">P6 Laws, rules &amp; guidance</a></li>
            </ul>
          </div>

          <div class="agenda-col">
            <span class="agenda-badge c4">04 CAPITAL</span>
            <div class="agenda-subtitle">Where is money going?</div>
            <ul class="agenda-links">
              <li><a href="#sec-investments">P6 Investments · $100M and above</a></li>
              <li><a href="#sec-infrastructure">P6 Infrastructure &amp; capacity</a></li>
            </ul>
          </div>

          <div class="agenda-col">
            <span class="agenda-badge c5">05 PEOPLE</span>
            <div class="agenda-subtitle">Who does the work?</div>
            <ul class="agenda-links">
              <li><a href="#sec-workforce-talent">P5 Workforce &amp; talent</a></li>
              <li><a href="#sec-leaders-said">P4 Leaders said</a></li>
            </ul>
          </div>
        </div>

        <div style="border-top: 1px solid rgba(255,255,255,0.12); padding-top: 6px; margin-top: 8px; font-size: 9.5px; line-height: 1.35; color: #94a3b8;">
          Also in this issue: <a href="#sec-regional-index" style="color: #93c5fd; text-decoration: underline;">Regional index · 9 regions</a> · <a href="#sec-supplier-risk" style="color: #93c5fd; text-decoration: underline;">Supplier &amp; governance risk</a> · <a href="#sec-rejected" style="color: #93c5fd; text-decoration: underline;">What we rejected this fortnight</a> · <a href="#sec-caution-note" style="color: #93c5fd; text-decoration: underline;">Caution note</a>. Not in this issue: upcoming events — no organiser's own page could be confirmed for the period. Every source name is a link to the original.
        </div>
      </nav>

      <!-- Callout: THE FEATURE -->
      <div class="p9-feature-callout">
        <div class="p9-feature-callout-top">
          <span>THE FEATURE · AI ATTACKS ON THE CODE YOU RUN</span>
          <span>PAGES 1–2</span>
        </div>
        <h2>The code that runs your business can cost you the business</h2>
        <p>Your business runs on code at every level: the firewalls and security tools guarding the doors, the database, the operating systems, the applications your own people built years ago, the free building blocks — and now what AI writes. Using a flaw in any of it has overtaken stolen passwords as the most common way in, the first such change in nineteen years. Three attacks, the eleven ways in, and eight things to ask for this month.</p>
      </div>

      <!-- Section: Feature P1 -->
      <section id="sec-feature-code">
        <div class="section-banner">
          <div class="section-banner-title">
            <span class="banner-theme-tag risk">03 RISK · P1</span>
            <span>FEATURE: THE CODE THAT RUNS YOUR BUSINESS</span>
          </div>
          <a href="#agenda" class="jump-agenda-btn">↑ Agenda</a>
        </div>

        <div style="font-size: 9.5px; font-weight: 800; color: #7f1d1d; text-transform: uppercase; letter-spacing: 0.5px; margin-top: 5px;">
          SOFTWARE SUPPLY CHAIN · WHY A CXO SHOULD CARE NOW
        </div>

        <div class="p9-prose-2col">
          <div>
            <p>When people say “our code”, they picture something a programmer wrote last month. The code your business actually depends on is older, far larger, and mostly bought in. It is the firewalls and security tools meant to guard the doors. It is the database holding your customers, orders and payments, and the operating system on every server, laptop and till. It is the applications your own people wrote years ago, often by staff who have since left. It is the free building blocks that modern software pulls in automatically, which nobody chose one by one. And last, and smallest, it is the code that artificial intelligence writes today.</p>
            <p>Any of them can contain a flaw, and an attacker does not care which. In Verizon’s 2026 breach report, using a flaw in software overtook stolen passwords as the single most common way into a business — 31% against 13%, the first such change in nineteen years — and the share of breaches involving a supplier rose from 30% to 48%.</p>
            <p>In most cases the fix already existed. One 2026 vendor study of enterprise breaches, reported in the trade press, found more than 60% began with a flaw for which a fix had already been published. The typical business takes 43 days to finish installing one. And for older systems there is no fix at all: when a supplier ends support, security updates simply stop, and nearly 40% of the most-targeted flaws of 2025 were in equipment already past that date.</p>
          </div>

          <div>
            <p>What has changed is who is doing this, and how little it now costs them. These are organised campaigns, not opportunists: months-long operations against the public libraries businesses download software from, some run by criminal enterprises and some tied by researchers to state-backed programmes. And the work is increasingly done by machines rather than people. Google’s researchers reported in November finding an attack system that compares software before and after a supplier publishes a fix, works out the flaw, writes the attack and runs it — with no person involved — and in one campaign the attackers used an AI assistant to choose targets. A fix is now a map for the attacker as well as a repair for you. Meanwhile AI writes a growing share of new code: in one supplier’s 2026 testing, 38–44% of coding tasks still produced a flaw someone could use, and a separate 2026 study found work co-written by one widely used AI coding assistant leaked passwords and access keys at about twice the normal rate — and that assistant is Claude Code, the tool used to draft this newsletter.</p>
            <div style="font-size: 10px; color: #475569; margin-bottom: 4px;">
              Open: <a href="https://www.verizon.com/about/news/breach-industry-wide-dbir-finds" target="_blank" rel="noopener noreferrer" class="src-link">Verizon DBIR 2026</a> · <a href="https://www.securityweek.com/verizon-dbir-2026-vulnerability-exploitation-overtakes-credential-theft-as-top-breach-vector/" target="_blank" rel="noopener noreferrer" class="src-link">SecurityWeek</a> · <a href="https://www.linuxinsider.com/?p=177700" target="_blank" rel="noopener noreferrer" class="src-link">TuxCare 2026, as reported</a> · <a href="https://blogs.cisco.com/?p=488364" target="_blank" rel="noopener noreferrer" class="src-link">Cisco</a> · <a href="https://www.acronis.com/en/tru/posts/unsupported-windows-and-actively-exploited-vulnerabilities-in-small-business-it/" target="_blank" rel="noopener noreferrer" class="src-link">Acronis</a> · <a href="https://www.csoonline.com/article/4249595/google-spots-the-first-hacker-ai-system-that-finds-and-exploits-flaws-autonomously.html" target="_blank" rel="noopener noreferrer" class="src-link">Google via CSO Online</a> · <a href="https://www.veracode.com/blog/2026-genai-code-security-report-ai-risk" target="_blank" rel="noopener noreferrer" class="src-link">Veracode</a> · <a href="https://blog.gitguardian.com/the-state-of-secrets-sprawl-2026/" target="_blank" rel="noopener noreferrer" class="src-link">GitGuardian</a>
            </div>
            <div style="font-size: 10px; font-weight: 700; color: #0f172a;">
              The feature continues on page 2 — three attacks, eleven routes in, and what to ask for.
            </div>
          </div>
        </div>
      </section>

      <!-- Page 1 Footer -->
      <footer class="page-footer-bar">
        <div class="page-footer-left">The AI Leadership Brief · Edition 09.15</div>
        <div class="page-footer-right">16–30 Nov 2026 · Page 1 of 6</div>
      </footer>
    </article>


    <!-- ==================== PAGE 2 OF 6 ==================== -->
    <article id="page-2" class="page-sheet">
      <!-- Top Running Header -->
      <div class="issue-top-header">
        <span>F O R T N I G H T L Y · E D I T I O N 0 9.1 5</span>
        <span>1 6 – 3 0 N O V 2 0 2 6 · P A G E 2 O F 6</span>
      </div>

      <div style="display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 4px;">
        <div style="font-family: 'Playfair Display', Georgia, serif; font-size: 16px; font-weight: 800; color: #122119;">The AI Leadership Brief</div>
        <div style="font-size: 10px; font-weight: 700; color: #64748b; text-transform: uppercase;">03 RISK · FEATURE (CONT.)</div>
      </div>

      <!-- Section: Feature Continued -->
      <div class="section-banner">
        <div class="section-banner-title">
          <span class="banner-theme-tag risk">03 RISK · P2</span>
          <span>FEATURE CONTINUED: WHAT IT COSTS, AND WHAT TO DO</span>
        </div>
        <a href="#agenda" class="jump-agenda-btn">↑ Agenda</a>
      </div>

      <div class="p9-p2-grid">
        <!-- LEFT COLUMN -->
        <div>
          <!-- THREE ATTACKS, AND WHAT THEY COST -->
          <div class="p9-subbox">
            <div class="p9-subbox-title">THREE ATTACKS, AND WHAT THEY COST</div>
            <table class="p9-mini-table">
              <tbody>
                <tr>
                  <td class="p9-mini-label">16 Nov 2026</td>
                  <td>An outside supplier’s own file was altered and served to visitors of about 178 organisations. None of their own systems was touched</td>
                </tr>
                <tr>
                  <td class="p9-mini-label">Feb–May 2026</td>
                  <td>One group ran a campaign against the public libraries that businesses download software from. Google’s security researchers helped affected customers in at least 15 industries and 13 countries. In one poisoned building block — reached indirectly by many AI systems — the attackers used an AI assistant to pick targets — recorded as one of the first times one was used to run an attack of this kind</td>
                </tr>
                <tr>
                  <td class="p9-mini-label">2025</td>
                  <td>~$1.4bn taken after malicious code reached the page customers see, by way of one developer’s own computer — the largest single theft of its kind</td>
                </tr>
                <tr>
                  <td class="p9-mini-label">77%</td>
                  <td>of businesses had an incident in the previous 12 months caused by software they did not write</td>
                </tr>
                <tr>
                  <td class="p9-mini-label">64%</td>
                  <td>of passwords and keys found exposed in 2022 still worked in January 2026 — a door left open tends to stay open for years</td>
                </tr>
              </tbody>
            </table>
            <div style="font-size: 9.5px; color: #475569; margin-top: 5px;">
              <a href="https://labs.cloudsecurityalliance.org/research/csa-research-note-optimjack-optimizely-script-supply-chain-2/" target="_blank" rel="noopener noreferrer" class="src-link">Cloud Security Alliance</a> · <a href="https://cloud.google.com/blog/topics/threat-intelligence/mitigation-guidance-for-supply-chain-compromise" target="_blank" rel="noopener noreferrer" class="src-link">Google Threat Intelligence</a> · <a href="https://snyk.io/articles/poisoned-security-scanner-backdooring-litellm" target="_blank" rel="noopener noreferrer" class="src-link">Snyk</a> · <a href="https://zerolabs.rubrik.com/reports/software-supply-chain-threat-landscape-2026-identity-crisis-code" target="_blank" rel="noopener noreferrer" class="src-link">Rubrik Zero Labs</a> · <a href="https://www.docker.com/?p=92640" target="_blank" rel="noopener noreferrer" class="src-link">Omdia via Docker</a> · <a href="https://blog.gitguardian.com/the-state-of-secrets-sprawl-2026/" target="_blank" rel="noopener noreferrer" class="src-link">GitGuardian</a>. In each case the victims’ own developers wrote nothing wrong.
            </div>
          </div>

          <!-- EIGHT THINGS TO ASK FOR THIS MONTH -->
          <div class="p9-subbox">
            <div class="p9-subbox-title">EIGHT THINGS TO ASK FOR THIS MONTH</div>
            <ol class="p9-num-list">
              <li><strong>1. A list of what your software is made of.</strong> Every outside piece inside your products and systems. If nobody can produce it this week, that is the finding</li>
              <li><strong>2. Log-ins that cannot be tricked out of people</strong> — a physical key or an app, not a code by text — for everyone who can change your software, and short-lived passwords for the machines that publish it</li>
              <li><strong>3. A test every AI-written repair must pass before it goes live</strong> — one that fails before the repair and passes after — plus a person reviewing anything touching payments, log-ins or safety</li>
              <li><strong>4. A deadline, in hours not weeks,</strong> for installing fixes on anything facing the internet that is already being attacked — with a temporary shield where the system itself cannot be changed — and a standing count of how many supplier fixes you are behind on today</li>
              <li><strong>5. An approved list of AI tools and add-ons,</strong> with anything outside it blocked from being installed</li>
              <li><strong>6. Someone testing you the way an attacker would,</strong> on a schedule, against everything of yours reachable from the internet. The flaw they find first is the one nobody inside thought to look for</li>
              <li><strong>7. A search of your own code for passwords and short cuts left inside it,</strong> starting with the systems your own people wrote — several times more likely to be holding one than anything public</li>
              <li><strong>8. A clause in supplier contracts</strong> holding them to the same list and the same notification deadline you are held to</li>
            </ol>
            <div style="font-size: 9.5px; color: #475569; margin-top: 5px;">
              <a href="https://blog.google/security/from-finding-to-fixing-reducing-maintainer-burden-with-automated-patches/" target="_blank" rel="noopener noreferrer" class="src-link">Google, automated patching</a> · <a href="https://unit42.paloaltonetworks.com/monitoring-npm-supply-chain-attacks/" target="_blank" rel="noopener noreferrer" class="src-link">Unit 42</a>
            </div>
          </div>

          <!-- A SEQUENCE A CXO CAN FUND -->
          <div class="p9-subbox">
            <div class="p9-subbox-title">A SEQUENCE A CXO CAN FUND</div>
            <table class="p9-mini-table">
              <tbody>
                <tr>
                  <td class="p9-mini-label" style="width: 65px;">30 days</td>
                  <td>Produce the list of what your software is made of. Put un-trickable log-ins on everyone who can change it. Rank by what is reachable in code you actually run and known to be exploited, not by raw severity counts — that is what turns a four-figure list into a two-figure one. Name the executive who owns it.</td>
                </tr>
                <tr>
                  <td class="p9-mini-label" style="width: 65px;">90 days</td>
                  <td>Put the test in place so no AI-written repair goes live unchecked. Cut AI tools and add-ons down to an approved list. Rehearse the 24-hour European notification once, as a drill.</td>
                </tr>
                <tr>
                  <td class="p9-mini-label" style="width: 65px;">1 year</td>
                  <td>Hold suppliers to the same list and the same deadline in contract. Report to the board how long you take to install fixes, next to the numbers you already report.</td>
                </tr>
              </tbody>
            </table>
            <div style="font-size: 9.5px; color: #64748b; font-style: italic; margin-top: 4px;">
              This sequence is the editor's. No organisation named in this feature has proposed or endorsed it.
            </div>
          </div>

          <!-- Navy CTA Box -->
          <div class="p9-cta-dark">
            <strong>Closing the code gaps in this article?</strong> People Prime Worldwide provides code review support — then AI QA, security and governance, AI modelling, and AI data services. Onsite or remote. <a href="https://www.people-prime.com/aiml-tech-services" target="_blank" rel="noopener noreferrer">people-prime.com/aiml-tech-services</a> · <a href="mailto:jay@people-prime.com">jay@people-prime.com</a>
          </div>
        </div>

        <!-- RIGHT COLUMN -->
        <div>
          <!-- THE SIX KINDS OF CODE YOUR BUSINESS RUNS ON -->
          <div class="p9-subbox">
            <div class="p9-subbox-title">THE SIX KINDS OF CODE YOUR BUSINESS RUNS ON</div>
            <table class="p9-mini-table">
              <tbody>
                <tr>
                  <td class="p9-mini-label">The kit guarding your doors</td>
                  <td>Firewalls, the equipment staff log in through from outside, and the security tools themselves. These alone account for 22% of attacks that use a flaw, up almost eight-fold in a year, and they are the most trusted software you own — which is exactly why they are targeted. In one 2026 campaign the attackers got in through a widely used security scanning tool and travelled onwards from there</td>
                </tr>
                <tr>
                  <td class="p9-mini-label">Your operating systems</td>
                  <td>On every server, laptop and till. When a supplier ends support, security updates stop altogether — and nearly 40% of the most-targeted flaws of 2025 were in equipment already past that date</td>
                </tr>
                <tr>
                  <td class="p9-mini-label">Your database</td>
                  <td>Where customers, orders and payments live. The supplier publishes fixes on a schedule; until you install them the flaw is public knowledge and your records are the prize</td>
                </tr>
                <tr>
                  <td class="p9-mini-label">Applications your own people wrote</td>
                  <td>Often a decade old, written by staff who have left, understood by nobody still in the building. No supplier is issuing fixes for these — you are the supplier, and usually nobody has been given the job</td>
                </tr>
                <tr>
                  <td class="p9-mini-label">The free building blocks</td>
                  <td>Small pieces of other people’s code pulled in automatically whenever your software is assembled, inside your website, your apps and the systems you sell. Nobody chose most of them one by one</td>
                </tr>
                <tr>
                  <td class="p9-mini-label">What AI writes now</td>
                  <td>New code produced far faster than before, with a measured failure rate, plus the assistants and add-ons that write it — most often installed without anyone approving it</td>
                </tr>
              </tbody>
            </table>
            <div style="font-size: 9.5px; color: #475569; margin-top: 5px;">
              Door-equipment figures from <a href="https://www.securityweek.com/verizon-dbir-flags-major-patch-delays-on-vpns-edge-appliances/" target="_blank" rel="noopener noreferrer" class="src-link">SecurityWeek</a> and <a href="https://www.csoonline.com/article/3970094/cybercriminals-switch-up-their-top-initial-access-vectors-of-choice.html" target="_blank" rel="noopener noreferrer" class="src-link">CSO Online</a> on the Verizon DBIR; the compromised security tool from <a href="https://snyk.io/articles/poisoned-security-scanner-backdooring-litellm" target="_blank" rel="noopener noreferrer" class="src-link">Snyk</a>; end-of-support from <a href="https://www.acronis.com/en/tru/posts/unsupported-windows-and-actively-exploited-vulnerabilities-in-small-business-it/" target="_blank" rel="noopener noreferrer" class="src-link">Acronis</a> and <a href="https://blogs.cisco.com/?p=488364" target="_blank" rel="noopener noreferrer" class="src-link">Cisco</a>. Which industries are most exposed is in the sector index on page 3.
            </div>
          </div>

          <!-- ELEVEN WAYS THE CODE YOU RUN GETS COMPROMISED -->
          <div class="p9-subbox">
            <div class="p9-subbox-title">ELEVEN WAYS THE CODE YOU RUN GETS COMPROMISED</div>
            <table class="p9-mini-table">
              <tbody>
                <tr>
                  <td class="p9-mini-label">Your own edge, probed</td>
                  <td>The largest single category. An attacker examines whatever you have facing the internet, finds a serious flaw nobody inside looked for, and walks in. AI has made the looking cheap</td>
                </tr>
                <tr>
                  <td class="p9-mini-label">A door someone left open</td>
                  <td>A short cut left in during building — a test log-in, a password written into the code, a hidden way in for staff — and never taken out. No supplier warning and no fix, so none of your patching ever touches it, and AI finds it as easily as your own people could have</td>
                </tr>
                <tr>
                  <td class="p9-mini-label">A fix you were given, unapplied</td>
                  <td>The supplier published the fix; you have not installed it. Their announcement is what arms the attacker, who takes the fix apart to learn exactly what it repairs. The published flaw becomes a map to your systems — and the average business takes 43 days</td>
                </tr>
                <tr>
                  <td class="p9-mini-label">A fix you published</td>
                  <td>Your own fix, taken apart the same way — so publishing it starts a clock rather than stopping one</td>
                </tr>
                <tr>
                  <td class="p9-mini-label">Someone else's script on your page</td>
                  <td>The tracking, chat or payment code your website loads from an outside supplier each time a customer visits. Nothing of yours has to change for this one — the supplier's file changes, and your customers get it</td>
                </tr>
                <tr>
                  <td class="p9-mini-label">Maintainer account</td>
                  <td>An attacker takes over the account of whoever looks after a building block you rely on, and issues a poisoned update</td>
                </tr>
                <tr>
                  <td class="p9-mini-label">Lookalike package</td>
                  <td>A near-identical name is pulled in by a typing slip or an automatic suggestion, and ships</td>
                </tr>
                <tr>
                  <td class="p9-mini-label">Build system</td>
                  <td>The machine that assembles your software is tampered with: what your people checked is not what went out</td>
                </tr>
                <tr>
                  <td class="p9-mini-label">Long-lived tokens</td>
                  <td>A stolen password belonging to one of your systems lets an attacker publish software as you</td>
                </tr>
                <tr>
                  <td class="p9-mini-label">AI tool or connector</td>
                  <td>An unapproved add-on quietly writes code into your systems that nobody checked</td>
                </tr>
                <tr>
                  <td class="p9-mini-label">An agent with standing access</td>
                  <td>An AI assistant connected to your systems that can be given orders by the documents and web pages it reads, rather than by you. On the leading 2026 industry list this is the top AI risk, and assistants acting beyond what they were allowed rose to third</td>
                </tr>
              </tbody>
            </table>
            <div style="font-size: 9.5px; color: #475569; margin-top: 5px;">
              Routes from <a href="https://www.verizon.com/about/news/breach-industry-wide-dbir-finds" target="_blank" rel="noopener noreferrer" class="src-link">Verizon DBIR 2026</a>, <a href="https://www.ibm.com/think/premium/threat-intelligence-report-industry-trends" target="_blank" rel="noopener noreferrer" class="src-link">IBM X-Force</a>, <a href="https://zerolabs.rubrik.com/reports/software-supply-chain-threat-landscape-2026-identity-crisis-code" target="_blank" rel="noopener noreferrer" class="src-link">Rubrik Zero Labs</a>, <a href="https://unit42.paloaltonetworks.com/monitoring-npm-supply-chain-attacks/" target="_blank" rel="noopener noreferrer" class="src-link">Unit 42</a> and <a href="https://cloud.google.com/blog/topics/threat-intelligence/mitigation-guidance-for-supply-chain-compromise" target="_blank" rel="noopener noreferrer" class="src-link">Google Threat Intelligence</a>, <a href="https://labs.cloudsecurityalliance.org/research/csa-research-note-optimjack-optimizely-script-supply-chain-2/" target="_blank" rel="noopener noreferrer" class="src-link">Cloud Security Alliance</a> and <a href="https://www.csoonline.com/article/3698533/owasp-lists-10-most-critical-large-language-model-vulnerabilities.html" target="_blank" rel="noopener noreferrer" class="src-link">OWASP via CSO Online</a>. The ordering and grouping are the editor's. The first four strike code you already run, whoever wrote it; the next five arrive from outside; the last two come with AI itself. Only the middle group is caught by knowing what your software is made of.
            </div>
          </div>
        </div>
      </div>

      <!-- Disclosure paragraph -->
      <div style="font-size: 9.5px; color: #475569; background: #faf9f5; border: 1px solid #e2ddd0; padding: 6px 10px; border-radius: 3px; margin: 4px 0 8px 0;">
        <strong>Disclosure.</strong> This feature is condensed from a longer analysis prepared by the editor. One widely cited figure in that analysis — more than 10,000 high- or critical-severity flaws found in a month by Anthropic's Mythos preview and its Glasswing partners — is the company's own count, largely still under embargo and not independently verified, and Anthropic makes Claude, with which this newsletter is drafted. We state it here rather than build the argument on it.
      </div>

      <!-- Section: THIS FORTNIGHT FOR YOUR ROLE -->
      <section id="sec-roles-week">
        <div class="section-banner">
          <div class="section-banner-title">
            <span class="banner-theme-tag act">05 PEOPLE · P2</span>
            <span>THIS FORTNIGHT FOR YOUR ROLE</span>
          </div>
          <a href="#agenda" class="jump-agenda-btn">↑ Agenda</a>
        </div>

        <div class="p9-roles-3x2">
          <div class="p9-role-card-3x2">
            <h4>CHIEF EXECUTIVE</h4>
            <p>Personal productivity is not profit. Ask for one number: what AI changed in the P&amp;L this quarter, and which process was redesigned to make it happen.</p>
          </div>
          <div class="p9-role-card-3x2">
            <h4>CFO</h4>
            <p>Most reported AI returns are time saved, not cash released. Decide now whether saved hours convert into capacity you will sell, or cost you will remove.</p>
          </div>
          <div class="p9-role-card-3x2">
            <h4>COO / RISK</h4>
            <p>Your biggest AI exposure this fortnight is not a model. It is the code already running your business — bought, inherited and borrowed alike. Pages 1–2.</p>
          </div>
          <div class="p9-role-card-3x2">
            <h4>SALES &amp; COMMERCIAL</h4>
            <p>Customer-side AI agents are reaching checkouts and payment rails. Decide whether yours accepts them before a competitor's does.</p>
          </div>
          <div class="p9-role-card-3x2">
            <h4>CHRO</h4>
            <p>One large bank tied its AI programme to published workforce principles and a funded skills plan, saying technology investment alone will not deliver capability.</p>
          </div>
          <div class="p9-role-card-3x2">
            <h4>GENERAL COUNSEL</h4>
            <p>EU synthetic-content labelling applies from 2 Dec, and an EU reporting duty for exploited flaws already applies. Both reach non-EU sellers.</p>
          </div>
        </div>
      </section>

      <!-- Page 2 Footer -->
      <footer class="page-footer-bar">
        <div class="page-footer-left">The AI Leadership Brief · Edition 09.15</div>
        <div class="page-footer-right">16–30 Nov 2026 · Page 2 of 6</div>
      </footer>
    </article>


    <!-- ==================== PAGE 3 OF 6 ==================== -->
    <article id="page-3" class="page-sheet">
      <!-- Top Running Header -->
      <div class="issue-top-header">
        <span>F O R T N I G H T L Y · E D I T I O N 0 9.1 5</span>
        <span>1 6 – 3 0 N O V 2 0 2 6 · P A G E 3 O F 6</span>
      </div>

      <div style="display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 4px;">
        <div style="font-family: 'Playfair Display', Georgia, serif; font-size: 16px; font-weight: 800; color: #122119;">The AI Leadership Brief</div>
        <div style="font-size: 10px; font-weight: 700; color: #64748b; text-transform: uppercase;">01 GROWTH · SECTOR INDEX</div>
      </div>

      <!-- Section: SECTOR INDEX · 23 INDUSTRIES -->
      <section id="sec-sector-index">
        <div class="section-banner">
          <div class="section-banner-title">
            <span class="banner-theme-tag">01 GROWTH · P3</span>
            <span>SECTOR INDEX · 23 INDUSTRIES</span>
          </div>
          <a href="#agenda" class="jump-agenda-btn">↑ Agenda</a>
        </div>

        <p style="font-size: 10.5px; line-height: 1.4; color: #334155; margin: 5px 0;">
          Twenty-three sectors are swept each edition against nine item types, adoption included. A row tagged <span class="badge-unqualified">UNQUALIFIED</span> rests on trade or secondary reporting we could not trace to a first-party release: it is published so the sector is covered, and should be weighed as weaker than the rest of the issue.
        </p>

        <div class="table-wrap">
          <table class="sector-index-table">
            <thead>
              <tr>
                <th style="width: 24px;">#</th>
                <th style="width: 145px;">SECTOR</th>
                <th>THIS FORTNIGHT</th>
                <th style="width: 120px;">SOURCE</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td class="sector-num">01</td>
                <td class="sector-name">Banking</td>
                <td>Commonwealth Bank said on 18 Nov it has put a five-agent AI system into its cyber defence, turning threat intelligence into action in minutes, and is making an AI security tool free to Australian businesses. Its security chief said the bank slowed some business development to accelerate vulnerability remediation.</td>
                <td class="sector-source"><a href="https://www.commbank.com.au/articles/newsroom/2026/11/commbank-agentic-shield-ai-cyber-defence.html" target="_blank" rel="noopener noreferrer" class="src-link">CommBank</a></td>
              </tr>
              <tr>
                <td class="sector-num">02</td>
                <td class="sector-name">Mortgage &amp; lending</td>
                <td><span class="badge-unqualified">UNQUALIFIED</span> A real-estate finance company said on 10 Nov it would launch an AI platform to automate debt-service-coverage lending workflows before year end. A stated plan, not a deployment, and the launch date had not passed at our deadline.</td>
                <td class="sector-source"><a href="https://www.accessnewswire.com/newsroom" target="_blank" rel="noopener noreferrer" class="src-link">ACCESS Newswire</a></td>
              </tr>
              <tr>
                <td class="sector-num">03</td>
                <td class="sector-name">Insurance</td>
                <td><span class="badge-unqualified">UNQUALIFIED</span> California's insurance department is surveying insurers on how they deploy AI, how they govern it and how far they depend on third-party vendors. Reported 19 Nov; we could not open the department's own notice.</td>
                <td class="sector-source"><a href="https://www.bevaya.ai/blog/november-2026-insurance-ai-trends-highlights" target="_blank" rel="noopener noreferrer" class="src-link">Insurance AI brief</a></td>
              </tr>
              <tr>
                <td class="sector-num">04</td>
                <td class="sector-name">Capital markets &amp; asset mgmt</td>
                <td><span class="badge-unqualified">UNQUALIFIED</span> HM Treasury reappointed two Financial Services AI Champions through July 2027 on 25 Nov, to carry the UK's financial-services AI adoption plan into scaled deployment. Reported by a single outlet.</td>
                <td class="sector-source"><a href="https://casrai.org/news/hm-treasury-reappoints-ai-champions-financial-services-research-2026" target="_blank" rel="noopener noreferrer" class="src-link">CASRAI</a></td>
              </tr>
              <tr>
                <td class="sector-num">05</td>
                <td class="sector-name">Healthcare providers</td>
                <td><span class="badge-unqualified">UNQUALIFIED</span> Great Ormond Street Hospital, with Hyland and AWS, announced an agentic AI programme described as a first in an NHS hospital, reported 26 Nov. Separately, EU and Northern Ireland rules set 28 Nov as a hard date for certain AI-enabled medical device registrations.</td>
                <td class="sector-source"><a href="https://riorundown.substack.com/p/ai-news-nov-26-2026-agentic-ai-infrastructure" target="_blank" rel="noopener noreferrer" class="src-link">Daily brief</a> · <a href="https://www.healthcare.digital/single-post/nelson-advisors-this-week-in-european-healthtech-medtech-and-health-ai-27th-november-2026" target="_blank" rel="noopener noreferrer" class="src-link">Nelson Advisors</a></td>
              </tr>
              <tr>
                <td class="sector-num">06</td>
                <td class="sector-name">Pharma &amp; life sciences</td>
                <td><span class="badge-unqualified">UNQUALIFIED</span> Isomorphic Labs raised a $5bn Series C on 17 Nov for AI drug design, co-led by Greenoaks and Sequoia Capital with Alphabet among backers. The largest AI round of the fortnight; we used a funding record, not the company's release.</td>
                <td class="sector-source"><a href="https://genztech.blog/funding-tracker/2026-11/" target="_blank" rel="noopener noreferrer" class="src-link">Funding record</a></td>
              </tr>
              <tr>
                <td class="sector-num">07</td>
                <td class="sector-name">Manufacturing &amp; industrials</td>
                <td>Manufacturing remained the most-attacked sector for a fifth year, at 27.7% of incidents, in IBM's 2026 threat report, with public-facing applications the common entry point.</td>
                <td class="sector-source"><a href="https://www.ibm.com/think/premium/threat-intelligence-report-industry-trends" target="_blank" rel="noopener noreferrer" class="src-link">IBM X-Force 2026</a></td>
              </tr>
              <tr>
                <td class="sector-num">08</td>
                <td class="sector-name">Automotive &amp; mobility</td>
                <td><span class="badge-before-period">BEFORE THIS PERIOD</span> Jan 2026. Audi said it was scaling AI across production and logistics, moving factory control to its own cloud platform: a weld-spatter detection system heading for series production at six plants, and a system that watches production steps in real time and flags faults early.</td>
                <td class="sector-source"><a href="https://www.audi.com/en/media-releases/audi-scales-up-deployment-of-artificial-intelligence-in-production-17002" target="_blank" rel="noopener noreferrer" class="src-link">Audi</a></td>
              </tr>
              <tr>
                <td class="sector-num">09</td>
                <td class="sector-name">Retail &amp; e-commerce</td>
                <td>Wesfarmers and Myer chief executives told a bank-hosted AI conference on 19 Nov that the gains come from redesigning how work is done, not from adoption alone. Retail sits alongside energy and telecoms in that panel.</td>
                <td class="sector-source"><a href="https://www.commbank.com.au/articles/newsroom/2026/11/accelerate-ai-10-takeaways-turning-ambition-into-impact.html" target="_blank" rel="noopener noreferrer" class="src-link">CommBank</a></td>
              </tr>
              <tr>
                <td class="sector-num">10</td>
                <td class="sector-name">Consumer goods</td>
                <td><span class="badge-before-period">BEFORE THIS PERIOD</span> Feb–Jun 2026. Unilever signed a five-year partnership with Google Cloud covering brand discovery and agentic commerce, and scaled AI-driven digital twins across its factories with Accenture. It reports a 10% capacity increase at its Raeford, North Carolina plant from that work.</td>
                <td class="sector-source"><a href="https://www.unilever.com/news/press-and-media/press-releases/2026/google-cloud-partnership-pioneers-next-generation-of-consumer-goods-technologies/" target="_blank" rel="noopener noreferrer" class="src-link">Unilever</a> · <a href="https://www.ciodive.com/news/unilever-tailors-ai-focus-business-outcomes/832799/?.tsrc=rss" target="_blank" rel="noopener noreferrer" class="src-link">CIO Dive</a></td>
              </tr>
              <tr>
                <td class="sector-num">11</td>
                <td class="sector-name">Energy &amp; utilities</td>
                <td>Origin Energy's chief executive joined the 19 Nov panel on converting AI adoption into productivity. CommBank's chief economist framed the stake as real wages and living standards rather than cost savings alone.</td>
                <td class="sector-source"><a href="https://www.commbank.com.au/articles/newsroom/2026/11/accelerate-ai-australia-productivity-business-redesign.html" target="_blank" rel="noopener noreferrer" class="src-link">CommBank</a></td>
              </tr>
              <tr>
                <td class="sector-num">12</td>
                <td class="sector-name">Oil, gas &amp; chemicals</td>
                <td><span class="badge-before-period">BEFORE THIS PERIOD</span> <span class="badge-unqualified">UNQUALIFIED</span> Jul 2026. Equinor was reported as having realised more than $330M of value from AI in industrial processes since 2020, $130M of it in 2025, mostly from conventional machine learning on operational data rather than newer tools.</td>
                <td class="sector-source"><a href="https://virtasant.com/ai-today/inside-how-shell-and-chevron-use-ai-in-industrial-automation" target="_blank" rel="noopener noreferrer" class="src-link">As reported</a></td>
              </tr>
              <tr>
                <td class="sector-num">13</td>
                <td class="sector-name">Telecommunications</td>
                <td>Deutsche Telekom's T.Capital fund put €100M into Mistral AI on 21 Nov, described as a first step toward giving German businesses and public bodies access to European AI. Telstra's chief executive separately joined the 19 Nov productivity panel.</td>
                <td class="sector-source"><a href="https://app.fundz.net/fundings/mistral-ai-funding-round-series-d-f917ad" target="_blank" rel="noopener noreferrer" class="src-link">Funding record</a> · <a href="https://www.commbank.com.au/articles/newsroom/2026/11/accelerate-ai-australia-productivity-business-redesign.html" target="_blank" rel="noopener noreferrer" class="src-link">CommBank</a></td>
              </tr>
              <tr>
                <td class="sector-num">14</td>
                <td class="sector-name">Media &amp; entertainment</td>
                <td><span class="badge-before-period">BEFORE THIS PERIOD</span> <span class="badge-unqualified">UNQUALIFIED</span> 2026. Disney agreed a $1bn investment deal with OpenAI, and Netflix was reported to have used generative AI on 300 titles during the year. Trade reporting; we could not open either company’s own announcement.</td>
                <td class="sector-source"><a href="https://www.ibc.org/artificial-intelligence/genai" target="_blank" rel="noopener noreferrer" class="src-link">IBC</a></td>
              </tr>
              <tr>
                <td class="sector-num">15</td>
                <td class="sector-name">Technology &amp; software</td>
                <td>AWS introduced controls for running AI agents in isolated environments and a trusted-access API with enterprise safeguards, announced 24 Nov. Google separately set a deadline for Workspace agents to move to a common tool protocol.</td>
                <td class="sector-source"><a href="https://dailyartifact.ai/tags/enterprise-ai" target="_blank" rel="noopener noreferrer" class="src-link">AWS, as listed</a> · <a href="https://samonai.substack.com/p/ai-brief-november-28-2026" target="_blank" rel="noopener noreferrer" class="src-link">Daily brief</a></td>
              </tr>
              <tr>
                <td class="sector-num">16</td>
                <td class="sector-name">Semiconductors &amp; hardware</td>
                <td>Microsoft activated its first AMD Helios rack-scale system in a research lab, AMD said on 28 Nov: liquid-cooled, 72 GPUs, 31TB of high-bandwidth memory, aimed at inference and slated for wider Azure use. Dell raised its fiscal 2027 revenue forecast to $202bn on AI server demand.</td>
                <td class="sector-source"><a href="https://riorundown.substack.com/p/ai-news-nov-28-2026-ai-infrastructure" target="_blank" rel="noopener noreferrer" class="src-link">AMD, as relayed</a> · <a href="https://dailyartifact.ai/tags/enterprise-ai" target="_blank" rel="noopener noreferrer" class="src-link">Dell, as listed</a></td>
              </tr>
              <tr>
                <td class="sector-num">17</td>
                <td class="sector-name">Professional &amp; legal services</td>
                <td><span class="badge-before-period">BEFORE THIS PERIOD</span> Jun 2026. Deloitte Legal surveyed 121 senior legal leaders and found 61% of legal departments in active AI deployment and 10% saying it is fully embedded, with pressure building on law firms to change how they price work.</td>
                <td class="sector-source"><a href="https://www.deloitte.com/uk/en/about/press-room/ai-set-to-reshape-legal-work-law-firm-pricing-and-legal-careers.html" target="_blank" rel="noopener noreferrer" class="src-link">Deloitte</a></td>
              </tr>
              <tr>
                <td class="sector-num">18</td>
                <td class="sector-name">Logistics &amp; supply chain</td>
                <td><span class="badge-unqualified">UNQUALIFIED</span> The halt on shipments of AI servers to Malaysia, Singapore, Thailand and Indonesia is the fortnight’s clearest AI supply-chain effect, with Dell and Supermicro said to have notified buyers there. Financial Times via Reuters, reaching us through a daily brief.</td>
                <td class="sector-source"><a href="https://samonai.substack.com/p/ai-brief-november-28-2026" target="_blank" rel="noopener noreferrer" class="src-link">FT via Reuters, as relayed</a></td>
              </tr>
              <tr>
                <td class="sector-num">19</td>
                <td class="sector-name">Construction &amp; real estate</td>
                <td><span class="badge-unqualified">UNQUALIFIED</span> Promise Robotics closed a C$40M (about US$28M) Series B led by White Star Capital, reported 18 Nov, to expand automated homebuilding capacity in North America. Below our $100M investments threshold, carried here as sector adoption.</td>
                <td class="sector-source"><a href="https://inbusinessphx.com/technology-innovation/ai-homebuilding-firm-raises-28m-following-phoenix-factory-announcement" target="_blank" rel="noopener noreferrer" class="src-link">In Business Phoenix</a></td>
              </tr>
              <tr>
                <td class="sector-num">20</td>
                <td class="sector-name">Agriculture</td>
                <td><span class="badge-unqualified">UNQUALIFIED</span> A farm-machinery maker's harvest automation and the USDA's use of AI and satellite data to modernise agricultural statistics were discussed at a farm broadcasters' convention, reported 28 Nov. Conference reporting, not a company release.</td>
                <td class="sector-source"><a href="https://www.farmprogress.com/week-agribusiness/this-week-in-agribusiness-november-28-2026" target="_blank" rel="noopener noreferrer" class="src-link">Farm Progress</a></td>
              </tr>
              <tr>
                <td class="sector-num">21</td>
                <td class="sector-name">Livestock &amp; herd management</td>
                <td><span class="badge-before-period">BEFORE THIS PERIOD</span> 10–13 Nov 2026. GEA showed DairyNet Intelligence at EuroTier, an AI assistant for its herd management system that pulls together health data on individual animals. Its CattleEye unit scores cows for lameness from video and covers more than 200,000 animals, with Danone and Arla among users.</td>
                <td class="sector-source"><a href="https://www.gea.com/ar/news/trade-press/2026/dairynet-intelligence-digital-herd-management/" target="_blank" rel="noopener noreferrer" class="src-link">GEA</a> · <a href="https://fortune.com/2025/06/26/ai-farming-cows-cattleeye-health-environment/" target="_blank" rel="noopener noreferrer" class="src-link">Fortune</a></td>
              </tr>
              <tr>
                <td class="sector-num">22</td>
                <td class="sector-name">Food &amp; beverages</td>
                <td><span class="badge-before-period">BEFORE THIS PERIOD</span> <span class="badge-unqualified">UNQUALIFIED</span> Jul 2026. Mondelēz was reported to be using AI to formulate products and steer campaigns, compressing development timelines that once ran into years — the same shift reported at Procter &amp; Gamble and Unilever.</td>
                <td class="sector-source"><a href="https://thenextweb.com/news/consumer-products-ai-makeover-shampoo-cookies" target="_blank" rel="noopener noreferrer" class="src-link">The Next Web</a></td>
              </tr>
              <tr>
                <td class="sector-num">23</td>
                <td class="sector-name">Public sector, defence &amp; education</td>
                <td>The European Commission published a draft fundamental-rights impact assessment template under Article 27 of the AI Act on 16 Nov; its AI Board met on 18 Nov. A check of the Commission's list on 25 Nov found no publicly announced fine against any model provider.</td>
                <td class="sector-source"><a href="https://www.originbrief.app/en/reports/ai-regulation-policy/2026-11-23/weekly" target="_blank" rel="noopener noreferrer" class="src-link">Regulation weekly</a> · <a href="https://ai.info/ethics/eu-ai-act-enforcement-fines-global-regulation-2026" target="_blank" rel="noopener noreferrer" class="src-link">AI Act status</a></td>
              </tr>
            </tbody>
          </table>
        </div>
      </section>

      <!-- Section: KEY NUMBERS -->
      <section id="sec-key-numbers" style="margin-top: 8px;">
        <div class="section-banner">
          <div class="section-banner-title">
            <span class="banner-theme-tag" style="background: #143826;">02 COST · P3</span>
            <span>KEY NUMBERS</span>
          </div>
          <a href="#agenda" class="jump-agenda-btn">↑ Agenda</a>
        </div>

        <div class="numbers-grid-6-clean" style="margin-top: 6px; grid-template-columns: repeat(6, 1fr);">
          <div class="stat-card-p5">
            <div class="stat-val-p5">31%</div>
            <div class="stat-desc-p5">of breaches began with exploiting a software flaw — now the top route, ahead of stolen credentials at 13% <a href="https://www.verizon.com/about/news/breach-industry-wide-dbir-finds" target="_blank" rel="noopener noreferrer" class="src-link">Verizon DBIR 2026</a></div>
          </div>

          <div class="stat-card-p5">
            <div class="stat-val-p5">48%</div>
            <div class="stat-desc-p5">of breaches involved a third party, up from 30% a year earlier <a href="https://www.verizon.com/about/news/breach-industry-wide-dbir-finds" target="_blank" rel="noopener noreferrer" class="src-link">Verizon DBIR 2026</a></div>
          </div>

          <div class="stat-card-p5">
            <div class="stat-val-p5">43 days</div>
            <div class="stat-desc-p5">median time to fully patch, up from 32 — while attackers move in minutes <a href="https://www.securityweek.com/verizon-dbir-2026-vulnerability-exploitation-overtakes-credential-theft-as-top-breach-vector/" target="_blank" rel="noopener noreferrer" class="src-link">SecurityWeek</a></div>
          </div>

          <div class="stat-card-p5">
            <div class="stat-val-p5">38–44%</div>
            <div class="stat-desc-p5">of AI-generated code tasks produced an exploitable flaw in one vendor's 2026 tests — its own benchmark <a href="https://www.veracode.com/blog/2026-genai-code-security-report-ai-risk" target="_blank" rel="noopener noreferrer" class="src-link">Veracode</a></div>
          </div>

          <div class="stat-card-p5">
            <div class="stat-val-p5">6%</div>
            <div class="stat-desc-p5">of companies say AI is fundamentally changing their business, against 80% of individuals reporting personal gains <a href="https://www.commbank.com.au/articles/newsroom/2026/11/accelerate-ai-10-takeaways-turning-ambition-into-impact.html" target="_blank" rel="noopener noreferrer" class="src-link">McKinsey, as quoted</a></div>
          </div>

          <div class="stat-card-p5">
            <div class="stat-val-p5">$5bn</div>
            <div class="stat-desc-p5">raised by one AI drug-design company on 17 Nov, the fortnight's largest round <a href="https://genztech.blog/funding-tracker/2026-11/" target="_blank" rel="noopener noreferrer" class="src-link">Funding record</a></div>
          </div>
        </div>

        <div style="font-size: 9.5px; color: #475569; margin-top: 6px;">
          Every sector shows its own source. <strong>Seven sectors produced no qualifying item inside 16–30 Nov; rather than leave them blank they carry an earlier, sourced item, tagged <span class="badge-before-period">BEFORE THIS PERIOD</span> with its date.</strong> Those are context, not news of the fortnight.
        </div>
      </section>

      <!-- Page 3 Footer -->
      <footer class="page-footer-bar">
        <div class="page-footer-left">The AI Leadership Brief · Edition 09.15</div>
        <div class="page-footer-right">16–30 Nov 2026 · Page 3 of 6</div>
      </footer>
    </article>


    <!-- ==================== PAGE 4 OF 6 ==================== -->
    <article id="page-4" class="page-sheet">
      <!-- Top Running Header -->
      <div class="issue-top-header">
        <span>F O R T N I G H T L Y · E D I T I O N 0 9.1 5</span>
        <span>1 6 – 3 0 N O V 2 0 2 6 · P A G E 4 O F 6</span>
      </div>

      <div style="display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 4px;">
        <div style="font-family: 'Playfair Display', Georgia, serif; font-size: 16px; font-weight: 800; color: #122119;">The AI Leadership Brief</div>
        <div style="font-size: 10px; font-weight: 700; color: #64748b; text-transform: uppercase;">01 GROWTH · REGIONAL INDEX</div>
      </div>

      <!-- Section: REGIONAL INDEX · WHO IS ADOPTING AI, WHERE -->
      <section id="sec-regional-index">
        <div class="section-banner">
          <div class="section-banner-title">
            <span class="banner-theme-tag">01 GROWTH · P4</span>
            <span>REGIONAL INDEX · WHO IS ADOPTING AI, WHERE</span>
          </div>
          <a href="#agenda" class="jump-agenda-btn">↑ Agenda</a>
        </div>

        <div style="margin-top: 5px;">
          <table class="regional-index-table">
            <tbody>
              <tr>
                <td style="width: 110px; font-weight: 700; color: #1e3a5f;">Global</td>
                <td>Using a flaw in software overtook stolen passwords as the top route into breaches, and third-party involvement in breaches rose to 48%. <em>Adoption:</em> a 5,200-leader study puts the most mature adopters near 4× reported return and the slowest near none. <em>Research:</em> a Chinese technology group published AI drug-discovery work in a peer-reviewed journal in late Nov, one of the few items this fortnight resting on peer review rather than a company claim. <a href="https://www.verizon.com/about/news/breach-industry-wide-dbir-finds" target="_blank" rel="noopener noreferrer" class="src-link">Verizon DBIR</a> · <a href="https://infotechlead.com/artificial-intelligence/enterprise-ai-leaders-achieve-4x-roi-but-only-20-percent-have-workforce-training-plans-microsoft-idc-report-99766" target="_blank" rel="noopener noreferrer" class="src-link">Microsoft/IDC, as reported</a></td>
              </tr>
              <tr>
                <td style="font-weight: 700; color: #1e3a5f;">United States</td>
                <td>California's attorney general sued a model maker on 17 Nov over alleged safeguard failures — allegations, untested. <em>Adoption:</em> Amazon's chief executive said in late Nov that its AI business had reached a $25bn annualised run rate. <span class="badge-unqualified">UNQUALIFIED</span> the run-rate figure reached us through a daily brief, not the company's filing. <a href="https://www.originbrief.app/en/reports/ai-regulation-policy/2026-11-23/weekly" target="_blank" rel="noopener noreferrer" class="src-link">Regulation weekly</a> · <a href="https://riorundown.substack.com/p/ai-news-nov-28-2026-ai-infrastructure" target="_blank" rel="noopener noreferrer" class="src-link">Daily brief</a> Universities were also reported in late Nov to be dropping AI-detection tools as too unreliable to act on. <a href="https://samonai.substack.com/p/ai-brief-november-28-2026" target="_blank" rel="noopener noreferrer" class="src-link">Daily brief</a></td>
              </tr>
              <tr>
                <td style="font-weight: 700; color: #1e3a5f;">Europe</td>
                <td>The Commission published an Article 27 impact-assessment template on 16 Nov; synthetic-content labelling applies from 2 Dec. <em>Adoption:</em> Deutsche Telekom's fund invested €100M in Mistral on 21 Nov to put European models in front of German businesses and public bodies. The Commission also opened EU4Health grant calls on 25 Nov aimed at healthcare AI deployment and data compliance. <a href="https://ai.info/ethics/eu-ai-act-enforcement-fines-global-regulation-2026" target="_blank" rel="noopener noreferrer" class="src-link">AI Act status</a> · <a href="https://app.fundz.net/fundings/mistral-ai-funding-round-series-d-f917ad" target="_blank" rel="noopener noreferrer" class="src-link">Funding record</a></td>
              </tr>
              <tr>
                <td style="font-weight: 700; color: #1e3a5f;">United Kingdom</td>
                <td><em>Adoption:</em> HM Treasury reappointed two Financial Services AI Champions on 25 Nov to carry the UK's financial-services AI adoption plan into scaled deployment. <span class="badge-unqualified">UNQUALIFIED</span> single-outlet report; we could not open the Treasury notice. <a href="https://casrai.org/news/hm-treasury-reappoints-ai-champions-financial-services-research-2026" target="_blank" rel="noopener noreferrer" class="src-link">CASRAI</a></td>
              </tr>
              <tr>
                <td style="font-weight: 700; color: #1e3a5f;">India</td>
                <td><em>Adoption:</em> Microsoft India and Samhita-CGF set out a programme on 20 Nov to take 3,000 MSMEs through AI adoption in 60 days, with a multilingual assistant to continue support after training, following a leadership dialogue in New Delhi. Industry leaders meeting in Mysuru on 26 Nov said Indian manufacturing lags global peers on AI deployment. <a href="https://www.businesstoday.in/latest/corporate/story/microsoft-to-help-3000-indian-msmes-adopt-ai-in-60-days-can-technology-transform-small-businesses-568854-2026-11-20" target="_blank" rel="noopener noreferrer" class="src-link">Business Today</a> · <a href="https://emergent.sh/news/mysuru-summit-calls-wider-ai-adoption" target="_blank" rel="noopener noreferrer" class="src-link">Mysuru summit</a></td>
              </tr>
              <tr>
                <td style="font-weight: 700; color: #1e3a5f;">Middle East</td>
                <td><span class="badge-unqualified">UNQUALIFIED</span> <em>Adoption:</em> an Israeli chipmaker spun out of Sony raised $100M on 26 Nov for low-power connectivity silicon used at the edge. Kuwait's health ministry described cross-border robotic surgery supported by AI at a medical summit held 26–28 Nov. <a href="https://aifundingtracker.com/ai-funding-news-november-26-2026/" target="_blank" rel="noopener noreferrer" class="src-link">Funding tracker</a> · <a href="https://riorundown.substack.com/p/ai-news-nov-29-2026-ai-infrastructure" target="_blank" rel="noopener noreferrer" class="src-link">Daily brief</a></td>
              </tr>
              <tr>
                <td style="font-weight: 700; color: #1e3a5f;">Japan</td>
                <td><span class="badge-unqualified">UNQUALIFIED</span> <em>Adoption:</em> a customer-engagement software company opened an enterprise AI roadshow in Tokyo on 24 Nov, telling Japanese technology leaders that 44% of enterprises are expanding AI deployments while 6% report meaningful business returns. The figures are the vendor's own, from the market it sells into. Japan also signalled penalties in a forthcoming AI framework. <a href="https://agilebrandguide.com/yesterdays-marketing-technology-ai-news-november-28-2026/" target="_blank" rel="noopener noreferrer" class="src-link">Press roundup</a> · <a href="https://samonai.substack.com/p/ai-brief-november-28-2026" target="_blank" rel="noopener noreferrer" class="src-link">Daily brief</a></td>
              </tr>
              <tr>
                <td style="font-weight: 700; color: #1e3a5f;">Australia</td>
                <td><em>Adoption:</em> at a bank-hosted AI conference on 18–19 Nov, chief executives from banking, telecoms, energy and retail said AI adoption has surged while productivity gains have not yet followed, and that the payoff depends on redesigning work. The host bank set out workforce principles tied to a A$90M skills programme. <a href="https://www.commbank.com.au/articles/newsroom/2026/11/accelerate-ai-10-takeaways-turning-ambition-into-impact.html" target="_blank" rel="noopener noreferrer" class="src-link">CommBank</a> · <a href="https://www.commbank.com.au/articles/newsroom/2026/11/workforce-principles.html" target="_blank" rel="noopener noreferrer" class="src-link">Workforce principles</a></td>
              </tr>
              <tr>
                <td style="font-weight: 700; color: #1e3a5f;">Canada</td>
                <td><span class="badge-unqualified">UNQUALIFIED</span> <em>Adoption:</em> a Canadian bank said on 27 Nov it had received 17 industry awards for AI work across banking and insurance, including a generative-AI assistant and an insurance decisioning tool. Awards are not outcomes; we report the claim, not its effect. <a href="https://newsminimalist.com/articles/bmo-wins-17-awards-for-ai-innovation-in-banking-and-insurance-4da680a4" target="_blank" rel="noopener noreferrer" class="src-link">As reported</a></td>
              </tr>
            </tbody>
          </table>
        </div>
      </section>

      <!-- Section: LEADERS SAID -->
      <section id="sec-leaders-said" style="margin-top: 8px;">
        <div class="section-banner">
          <div class="section-banner-title">
            <span class="banner-theme-tag act">05 PEOPLE · P4</span>
            <span>LEADERS SAID</span>
          </div>
          <a href="#agenda" class="jump-agenda-btn">↑ Agenda</a>
        </div>

        <div style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 3px; padding: 7px 11px; margin-top: 4px; font-size: 10.8px; line-height: 1.4; color: #1e293b;">
          Speaking with the chief executive of Commonwealth Bank at its Sydney conference on 18 Nov, Microsoft's chairman and chief executive said the next phase of AI adoption will require companies to rethink intellectual property, how people work, and how they manage cyber security risk. <strong>Our summary:</strong> all three are board-level questions rather than technology ones, and two of them are the subject of this edition. <a href="https://www.commbank.com.au/articles/newsroom/2026/11/satya-nadella-matt-comyn-acclerate-ai.html" target="_blank" rel="noopener noreferrer" class="src-link">CommBank newsroom</a>
        </div>
      </section>

      <!-- Section: SUPPLIER & GOVERNANCE RISK -->
      <section id="sec-supplier-risk" style="margin-top: 8px;">
        <div class="section-banner">
          <div class="section-banner-title">
            <span class="banner-theme-tag risk">03 RISK · P4</span>
            <span>SUPPLIER &amp; GOVERNANCE RISK</span>
          </div>
          <a href="#agenda" class="jump-agenda-btn">↑ Agenda</a>
        </div>

        <div style="margin-top: 5px;">
          <table class="regional-index-table">
            <tbody>
              <tr>
                <td style="width: 110px; font-weight: 700; color: #7f1d1d;">Vendor scripts</td>
                <td>On 16 November an attacker wrote malicious loader code into the customer-editable JavaScript field of a digital-experience platform used by many large sites, reaching visitors at about 178 organisations. <strong>The affected companies’ own systems were untouched</strong> — the vendor’s file changed and their visitors received it. Ask which third-party scripts your checkout and account pages load, and from where. <a href="https://labs.cloudsecurityalliance.org/research/csa-research-note-optimjack-optimizely-script-supply-chain-2/" target="_blank" rel="noopener noreferrer" class="src-link">Cloud Security Alliance</a> · <a href="https://www.secureworld.io/industry-news/third-party-script-hijack-optimjack" target="_blank" rel="noopener noreferrer" class="src-link">SecureWorld</a></td>
              </tr>
              <tr>
                <td style="font-weight: 700; color: #7f1d1d;">Hardware supply</td>
                <td>Nvidia told manufacturing partners to stop shipping servers containing its chips to Malaysia, Singapore, Thailand and Indonesia after new US export licence requirements, with Dell and Supermicro said to have informed buyers in those countries. <strong>If your capacity plan assumes delivery into those markets, re-check it.</strong> <span class="badge-unqualified">UNQUALIFIED</span> Financial Times via Reuters, reaching us through a daily brief. <a href="https://samonai.substack.com/p/ai-brief-november-28-2026" target="_blank" rel="noopener noreferrer" class="src-link">As relayed</a></td>
              </tr>
              <tr>
                <td style="font-weight: 700; color: #7f1d1d;">Agent containment</td>
                <td>AWS introduced controls for running agents in isolated environments and a trusted-access API with enterprise safeguards on 24 Nov. <strong>This shifts work onto whoever integrated an agent into your systems.</strong> <span class="badge-unqualified">UNQUALIFIED</span> vendor announcements reaching us through trade listings. <a href="https://dailyartifact.ai/tags/enterprise-ai" target="_blank" rel="noopener noreferrer" class="src-link">As listed</a> · <a href="https://samonai.substack.com/p/ai-brief-november-28-2026" target="_blank" rel="noopener noreferrer" class="src-link">Daily brief</a></td>
              </tr>
              <tr>
                <td style="font-weight: 700; color: #7f1d1d;">Protocol deadlines</td>
                <td>A second vendor set a deadline for its workplace agents to move to a common tool protocol, after which integrations built the old way stop working. <strong>Ask which agent integrations carry a supplier deadline nobody has told you about.</strong> <span class="badge-unqualified">UNQUALIFIED</span> reported through a daily brief. <a href="https://samonai.substack.com/p/ai-brief-november-28-2026" target="_blank" rel="noopener noreferrer" class="src-link">Daily brief</a></td>
              </tr>
              <tr>
                <td style="font-weight: 700; color: #7f1d1d;">Agent payments</td>
                <td>Kenya's regulator was reported to be requiring human approval for payments initiated by AI agents. <strong>The governance question it forces is the same everywhere: who signs?</strong> <span class="badge-unqualified">UNQUALIFIED</span> single daily brief; we could not open the regulator's notice. <a href="https://samonai.substack.com/p/ai-brief-november-28-2026" target="_blank" rel="noopener noreferrer" class="src-link">Daily brief</a></td>
              </tr>
            </tbody>
          </table>
        </div>
      </section>

      <!-- Section: WHAT WE REJECTED THIS FORTNIGHT -->
      <section id="sec-rejected" style="margin-top: 8px;">
        <div class="section-banner">
          <div class="section-banner-title">
            <span class="banner-theme-tag risk">03 RISK · P4</span>
            <span>WHAT WE REJECTED THIS FORTNIGHT</span>
          </div>
          <a href="#agenda" class="jump-agenda-btn">↑ Agenda</a>
        </div>

        <div style="background: #fdfcf7; border: 1px solid #e2ddd0; border-radius: 3px; padding: 7px 11px; margin-top: 4px; font-size: 10.5px; line-height: 1.4; color: #1e293b;">
          Published so you can see the standard being applied. <strong>An item widely circulated from India</strong> reported 18.71 crore "AI" procedures in dairy cattle; the abbreviation meant artificial insemination, not artificial intelligence, and the item was dropped. <strong>A financial-regulator guidance item</strong> on AI agents was dated 19 October, outside this window, and was dropped rather than presented as new. <strong>Two banking items</strong> — an updated agentic-AI guidance claim and a first agentic bank payment by a pizza retailer — traced only to other newsletters, which we do not use as sources at any tier, and were dropped despite being the strongest banking material we saw. <strong>One earnings release</strong> calling AI an end-market was dropped: removing the word AI left the story intact.
        </div>
      </section>

      <!-- Section: LEADERSHIP ACTIONS THIS FORTNIGHT -->
      <section id="sec-leadership-actions" style="margin-top: 8px;">
        <div class="section-banner">
          <div class="section-banner-title">
            <span class="banner-theme-tag risk">03 RISK · P4</span>
            <span>LEADERSHIP ACTIONS THIS FORTNIGHT</span>
          </div>
          <a href="#agenda" class="jump-agenda-btn">↑ Agenda</a>
        </div>

        <div class="p9-prose-2col" style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 3px; padding: 8px 12px; font-size: 10.5px; line-height: 1.42;">
          <div>
            <p>1. Ask for the list of third-party packages your products ship. If nobody can produce it this week, that is the finding.</p>
            <p>2. Name one person accountable for AI returns, not AI adoption.</p>
            <p>3. Set a patch deadline for internet-facing, actively exploited flaws, in hours not weeks.</p>
            <p>4. Require a failing-then-passing test for every AI-generated security fix before it merges.</p>
            <p>5. Turn on phishing-resistant MFA for every code maintainer and build identity.</p>
            <p style="margin-bottom: 0;">6. Decide your position on customer-side AI agents at your checkout, and write it down.</p>
          </div>
          <div>
            <p>7. Check whether EU synthetic-content labelling applies to anything you publish after 2 Dec.</p>
            <p>8. Pick one process to redesign around AI this quarter. Measure it in money, not hours.</p>
            <p>9. Ask which of your AI vendors also authored the research you are quoting back to the board.</p>
            <p>10. Confirm who may approve a payment initiated by an AI agent — a person, or a mandate with a limit.</p>
            <p style="margin-bottom: 0;">11. Check whether any server or GPU order routes through Malaysia, Singapore, Thailand or Indonesia.</p>
          </div>
        </div>
      </section>

      <!-- Page 4 Footer -->
      <footer class="page-footer-bar">
        <div class="page-footer-left">The AI Leadership Brief · Edition 09.15</div>
        <div class="page-footer-right">16–30 Nov 2026 · Page 4 of 6</div>
      </footer>
    </article>


    <!-- ==================== PAGE 5 OF 6 ==================== -->
    <article id="page-5" class="page-sheet">
      <!-- Top Running Header -->
      <div class="issue-top-header">
        <span>F O R T N I G H T L Y · E D I T I O N 0 9.1 5</span>
        <span>1 6 – 3 0 N O V 2 0 2 6 · P A G E 5 O F 6</span>
      </div>

      <div style="display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 4px;">
        <div style="font-family: 'Playfair Display', Georgia, serif; font-size: 16px; font-weight: 800; color: #122119;">The AI Leadership Brief</div>
        <div style="font-size: 10px; font-weight: 700; color: #64748b; text-transform: uppercase;">01 GROWTH · THE LEAD</div>
      </div>

      <!-- Section: LEAD: THE RETURNS GAP -->
      <section id="sec-lead-returns">
        <div class="section-banner">
          <div class="section-banner-title">
            <span class="banner-theme-tag">01 GROWTH · P5</span>
            <span>LEAD: THE RETURNS GAP</span>
          </div>
          <a href="#agenda" class="jump-agenda-btn">↑ Agenda</a>
        </div>

        <div style="margin-top: 5px;">
          <div style="font-size: 10px; font-weight: 800; color: #1e3a5f; text-transform: uppercase; letter-spacing: 0.5px; margin-bottom: 2px;">
            ENTERPRISE AI · 17–30 NOV 2026 · GLOBAL
          </div>
          <h2 style="font-family: 'Playfair Display', Georgia, serif; font-size: 16px; font-weight: 800; line-height: 1.25; color: #122119; margin-bottom: 6px;">
            Almost everyone reports working faster. Almost nobody reports a different business.
          </h2>

          <div class="two-col-equal" style="gap: 14px; margin-bottom: 6px;">
            <div style="font-size: 10.8px; line-height: 1.43; color: #1c2e24;">
              <p style="margin-bottom: 5px;">
                Three separate pieces of evidence landed in this fortnight, and they point the same way. At a bank-hosted AI conference in Sydney on 19 November, a McKinsey partner told the audience that <strong>80% of people in organisations report personal productivity gains from AI, while only 6% of companies say it is fundamentally changing their business.</strong> The panel's conclusion was that the gains come from redesigning how work is done, not from adoption itself.
              </p>
              <p style="margin-bottom: 5px;">
                A software company's November study, based on IDC research across more than 5,200 business and technology leaders in 28 industries, puts the most mature adopters at an average <strong>4× reported return</strong>, with 39% reporting at least 5×. Among slower adopters, 4% report returns above that threshold. The report states these are <strong>survey-reported figures, not independently audited results</strong>, and the company sells the tools being measured.
              </p>
              <p style="margin-bottom: 5px;">
                A research firm's report published on 30 November, surveying more than 800 enterprise technology leaders across North America, Europe and Asia-Pacific, forecasts that <strong>half of CIOs will miss their AI return targets in 2027</strong>. It names three causes: data foundations that cannot feed the models, organisational resistance to changing the process, and timelines set without allowing for that change. This is a forecast, not a measurement.
              </p>
              <div style="font-size: 10px; color: #475569;">
                Open: <a href="https://www.commbank.com.au/articles/newsroom/2026/11/accelerate-ai-10-takeaways-turning-ambition-into-impact.html" target="_blank" rel="noopener noreferrer" class="src-link">CommBank Accelerate AI, 19 Nov</a> · <a href="https://www.commbank.com.au/articles/newsroom/2026/11/accelerate-ai-australia-productivity-business-redesign.html" target="_blank" rel="noopener noreferrer" class="src-link">CommBank, 18 Nov</a> · <a href="https://infotechlead.com/artificial-intelligence/enterprise-ai-leaders-achieve-4x-roi-but-only-20-percent-have-workforce-training-plans-microsoft-idc-report-99766" target="_blank" rel="noopener noreferrer" class="src-link">Microsoft/IDC, as reported</a> · <a href="https://emergent.sh/news/half-cios-miss-ai-roi-targets-2027-forrester" target="_blank" rel="noopener noreferrer" class="src-link">Forrester, as reported</a>
              </div>
            </div>

            <div>
              <div class="business-lens-box" style="background: #f0fdf4; border-left: 3px solid #16a34a; padding: 8px 12px;">
                <div class="business-lens-label" style="color: #166534;">OUR SUMMARY · WHY THIS IS THE LEAD</div>
                <p style="font-size: 10.8px; line-height: 1.4; color: #14532d; margin-bottom: 5px;">
                  The three findings disagree on the numbers and agree on the shape: <strong>time saved is not money earned</strong>, and the conversion is a management act, not a technical one.
                </p>
                <p style="font-size: 10.8px; line-height: 1.4; color: #14532d; margin-bottom: 5px;">
                  For a business CXO this is the whole question. If your people are faster and your margin is unchanged, the saved hours went somewhere — usually back into the same process, which still has the same number of steps and the same number of people.
                </p>
                <p style="font-size: 10.8px; line-height: 1.4; color: #14532d; margin-bottom: 5px;">
                  Two of the three sources sell AI products or advice into the market they are measuring. We report the figures with that stated, and we would not treat any of them as an audited result.
                </p>
                <p style="font-size: 10.8px; line-height: 1.4; color: #14532d; margin: 0;">
                  What none of them measures is the thing a CXO actually needs: cash released, revenue added, or headcount redeployed. <strong>That number exists only inside your own business</strong>, and this fortnight's evidence is a prompt to go and find it.
                </p>
              </div>
            </div>
          </div>

          <!-- Advisory Box -->
          <div class="p9-advisory-box">
            <div class="p9-advisory-title">ADVISORY · HOW TO TURN THIS INTO PROFIT · THE EDITOR'S VIEW</div>
            <p>
              The firms reporting returns are not the ones that bought the most licences; on this fortnight's evidence they are the ones that changed a process. <strong>Pick one process this quarter and redesign it</strong>, rather than accelerating every process at once. Choose one where the output is countable — quotes issued, claims settled, invoices cleared — set the baseline first, and hold one named executive accountable for the money, not the adoption rate. Then decide in advance what you will do with the capacity you free: sell it, or remove it. If neither, the gain stays as time and never reaches the P&amp;L. This advisory is the editor's.
            </p>
          </div>
        </div>
      </section>

      <!-- Section: THE THREE PIECES OF EVIDENCE, WEIGHED -->
      <section style="margin-top: 8px;">
        <div class="section-banner">
          <div class="section-banner-title">
            <span class="banner-theme-tag" style="background: #143826;">02 COST · P5</span>
            <span>THE THREE PIECES OF EVIDENCE, WEIGHED</span>
          </div>
          <a href="#agenda" class="jump-agenda-btn">↑ Agenda</a>
        </div>

        <div class="table-wrap" style="margin-top: 5px;">
          <table class="brief-table">
            <thead>
              <tr>
                <th style="width: 165px;">SOURCE &amp; DATE</th>
                <th>WHAT IT ACTUALLY MEASURED</th>
                <th style="width: 170px;">SAMPLE</th>
                <th style="width: 160px;">WHOSE INTEREST</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td><strong>McKinsey, quoted at a bank conference · 19 Nov</strong></td>
                <td>Self-reported personal productivity gain, against self-reported company-level business change</td>
                <td>Not stated in the report we could open</td>
                <td>Advisory firm that sells AI transformation work</td>
              </tr>
              <tr>
                <td><strong>Microsoft with IDC · 12 Nov, circulated through the fortnight</strong></td>
                <td>Self-reported return multiples by adoption maturity; the report states these are not audited</td>
                <td>5,200+ business and technology leaders, 28 industries</td>
                <td>Vendor of the tools being measured</td>
              </tr>
              <tr>
                <td><strong>Forrester · 30 Nov</strong></td>
                <td>A forecast that half of CIOs will miss 2027 AI return targets, with three named causes</td>
                <td>800+ enterprise technology leaders, three regions</td>
                <td>Research firm selling the analysis; no AI product</td>
              </tr>
            </tbody>
          </table>
        </div>
        <div style="font-size: 9.5px; color: #475569; margin-top: 4px;">
          <strong>How to read this table.</strong> None of the three is an audited financial result, and two are produced by sellers into the market they measure. We publish them because they are the best available evidence this fortnight and because they agree with each other on direction, not because any one of them is proof. <strong>Our summary:</strong> treat all three as a prompt to measure your own returns, not as a benchmark to be compared against.
        </div>
      </section>

      <!-- Section: ONE PROCESS, ACTUALLY REDESIGNED -->
      <section style="margin-top: 8px;">
        <div class="section-banner">
          <div class="section-banner-title">
            <span class="banner-theme-tag">01 GROWTH · P5</span>
            <span>ONE PROCESS, ACTUALLY REDESIGNED</span>
          </div>
          <a href="#agenda" class="jump-agenda-btn">↑ Agenda</a>
        </div>
        <div style="font-size: 10.8px; line-height: 1.42; color: #1e293b; margin-top: 4px;">
          The clearest in-window example of the thing the evidence says is missing came from a bank's own security function. Commonwealth Bank said on 18 November that a five-agent AI system now turns cyber threat intelligence into action <strong>in minutes</strong>, and that the bank had reprioritised work to do it — slowing some business development to fix known flaws faster and modernise sooner. <strong>Our summary:</strong> note what makes this different from a productivity pilot. The unit of change is a process with a measurable cycle time, there is a stated trade-off in what got slowed, and an executive owns the result. That is the shape the evidence above is asking for. <a href="https://www.commbank.com.au/articles/newsroom/2026/11/commbank-agentic-shield-ai-cyber-defence.html" target="_blank" rel="noopener noreferrer" class="src-link">CommBank, 18 Nov</a>
        </div>
      </section>

      <!-- Section: WORKFORCE & TALENT -->
      <section id="sec-workforce-talent" style="margin-top: 8px;">
        <div class="section-banner">
          <div class="section-banner-title">
            <span class="banner-theme-tag act">05 PEOPLE · P5</span>
            <span>WORKFORCE &amp; TALENT</span>
          </div>
          <a href="#agenda" class="jump-agenda-btn">↑ Agenda</a>
        </div>
        <div style="display: grid; grid-template-columns: 120px 1fr; gap: 10px; margin-top: 5px; font-size: 10.8px; line-height: 1.4; color: #1e293b;">
          <div style="font-weight: 700; color: #143826;">Skills before tools</div>
          <div>
            Commonwealth Bank set out workforce principles on 18 Nov tied to a A$90M skills programme, its chief executive saying technology investment alone will not deliver capability. In the same fortnight's 5,200-leader study, only about 20% of organisations reported having a workforce training plan for AI. <strong>That gap is the returns gap above, seen from the people side.</strong> <a href="https://www.commbank.com.au/articles/newsroom/2026/11/workforce-principles.html" target="_blank" rel="noopener noreferrer" class="src-link">CommBank</a> · <a href="https://infotechlead.com/artificial-intelligence/enterprise-ai-leaders-achieve-4x-roi-but-only-20-percent-have-workforce-training-plans-microsoft-idc-report-99766" target="_blank" rel="noopener noreferrer" class="src-link">Microsoft/IDC, as reported</a>
          </div>
        </div>
      </section>

      <!-- Section: WHAT WOULD CHANGE OUR MIND -->
      <section style="margin-top: 8px;">
        <div class="section-banner">
          <div class="section-banner-title">
            <span class="banner-theme-tag" style="background: #143826;">02 COST · P5</span>
            <span>WHAT WOULD CHANGE OUR MIND</span>
          </div>
          <a href="#agenda" class="jump-agenda-btn">↑ Agenda</a>
        </div>
        <div style="font-size: 10.5px; line-height: 1.4; color: #1e293b; margin-top: 4px;">
          A lead should say what would refute it. A vendor roadshow in Tokyo on 24 Nov put 44% of enterprises expanding AI deployments against 6% reporting meaningful returns — consistent with the lead, though the figures are the vendor's own. <strong>What would cut against it is a credible, audited account of AI returns at scale from an organisation with nothing to sell.</strong> None appeared in this window. If one appears, we will lead on it. <span class="badge-unqualified">UNQUALIFIED</span> the Tokyo figures reached us through a press roundup. <a href="https://agilebrandguide.com/yesterdays-marketing-technology-ai-news-november-28-2026/" target="_blank" rel="noopener noreferrer" class="src-link">Press roundup</a>
        </div>
      </section>

      <!-- Ask Your Leadership Team Box -->
      <div class="ask-team-box" style="margin-top: 8px;">
        <div class="ask-team-label">ASK YOUR LEADERSHIP TEAM · EDITOR'S QUESTIONS</div>
        <div class="p9-prose-2col" style="margin-top: 3px; font-size: 10.5px;">
          <ul class="lens-questions-list" style="margin-left: 14px;">
            <li>What did AI change in our P&amp;L last quarter — and who owns that number?</li>
            <li>Which process did we redesign, as opposed to speed up?</li>
            <li>If our people saved hours, where did those hours go?</li>
          </ul>
          <ul class="lens-questions-list" style="margin-left: 14px;">
            <li>Which of our AI suppliers also supplies the research we are quoting back to ourselves?</li>
            <li>What would we slow down to make one AI redesign actually happen?</li>
          </ul>
        </div>
      </div>

      <!-- Page 5 Footer -->
      <footer class="page-footer-bar">
        <div class="page-footer-left">The AI Leadership Brief · Edition 09.15</div>
        <div class="page-footer-right">16–30 Nov 2026 · Page 5 of 6</div>
      </footer>
    </article>


    <!-- ==================== PAGE 6 OF 6 ==================== -->
    <article id="page-6" class="page-sheet">
      <!-- Top Running Header -->
      <div class="issue-top-header">
        <span>F O R T N I G H T L Y · E D I T I O N 0 9.1 5</span>
        <span>1 6 – 3 0 N O V 2 0 2 6 · P A G E 6 O F 6</span>
      </div>

      <div style="display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 4px;">
        <div style="font-family: 'Playfair Display', Georgia, serif; font-size: 16px; font-weight: 800; color: #122119;">The AI Leadership Brief</div>
        <div style="font-size: 10px; font-weight: 700; color: #64748b; text-transform: uppercase;">02 COST · 03 RISK · 04 CAPITAL</div>
      </div>

      <!-- Section: MODEL RELEASES AND PRICES -->
      <section id="sec-model-releases">
        <div class="section-banner">
          <div class="section-banner-title">
            <span class="banner-theme-tag" style="background: #143826;">02 COST · P6</span>
            <span>MODEL RELEASES AND PRICES</span>
          </div>
          <a href="#agenda" class="jump-agenda-btn">↑ Agenda</a>
        </div>

        <table class="regional-index-table" style="margin-top: 4px;">
          <tbody>
            <tr>
              <td style="width: 115px; font-weight: 700; color: #143826;">17 Nov</td>
              <td>OpenAI released GPT-6.2 Astra and Sol. Astra is listed at $8 per million input and $40 per million output tokens, which the tracker puts at 20% below the previous Astra; Sol stays at $2 / $10. <span class="badge-unqualified">UNQUALIFIED</span> prices taken from a release tracker, not the vendor's pricing page. <a href="https://tooldirectory.ai/blog/ai-tools-news-november-2026" target="_blank" rel="noopener noreferrer" class="src-link">Release tracker</a></td>
            </tr>
            <tr>
              <td style="font-weight: 700; color: #143826;">18 Nov</td>
              <td>Google released Gemini 4 Neon as a middle tier at $3 / $15 per million tokens, below Carbon's standard $4 / $20, which takes effect from 1 December. If you budgeted on Carbon's introductory rate, that budget changes this week. <span class="badge-unqualified">UNQUALIFIED</span> same tracker. <a href="https://tooldirectory.ai/blog/ai-tools-news-november-2026" target="_blank" rel="noopener noreferrer" class="src-link">Release tracker</a></td>
            </tr>
            <tr>
              <td style="font-weight: 700; color: #143826;">16–27 Nov</td>
              <td>Also released: Alibaba's Qwen4-Max (16 Nov), Moonshot's Kimi K3.1 Pro Prime and Thinking Machines' Inkling 2 Mini (both 20 Nov), and DeepSeek's v4-pro (27 Nov). Anthropic's Fable 5.2 is listed at $8 / $40 with a one-million-token context. We name all makers on the same basis and rank none. <a href="https://llmgateway.io/timeline" target="_blank" rel="noopener noreferrer" class="src-link">Release timeline</a></td>
            </tr>
          </tbody>
        </table>
      </section>

      <!-- Section: LAWS, RULES & GUIDANCE -->
      <section id="sec-laws-guidance" style="margin-top: 8px;">
        <div class="section-banner">
          <div class="section-banner-title">
            <span class="banner-theme-tag risk">03 RISK · P6</span>
            <span>LAWS, RULES &amp; GUIDANCE</span>
          </div>
          <a href="#agenda" class="jump-agenda-btn">↑ Agenda</a>
        </div>

        <table class="regional-index-table" style="margin-top: 4px;">
          <tbody>
            <tr>
              <td style="width: 115px; font-weight: 700; color: #7f1d1d;">EU · 2 Dec</td>
              <td>The AI Act's synthetic-content transparency duties apply from 2 December 2026 after a four-month deferral. Headline penalties under the Act remain up to €35M or 7% of global turnover for prohibited practices. A check of the Commission's position on 25 Nov found no publicly announced fine against a model provider to date. <a href="https://thebotpost.com/ai-news/ai-regulation-eu-us-india-china-compared" target="_blank" rel="noopener noreferrer" class="src-link">AI Act timeline</a> · <a href="https://ai.info/ethics/eu-ai-act-enforcement-fines-global-regulation-2026" target="_blank" rel="noopener noreferrer" class="src-link">Enforcement status</a></td>
            </tr>
            <tr>
              <td style="font-weight: 700; color: #7f1d1d;">EU · in force</td>
              <td>Under the Cyber Resilience Act, manufacturers selling into the EU must give an early warning of an actively exploited vulnerability within 24 hours. This has applied since 11 September 2026; full obligations follow on 11 December 2027. It reaches flaws in third-party components, not only your own code. <a href="https://digital-strategy.ec.europa.eu/en/policies/cra-reporting" target="_blank" rel="noopener noreferrer" class="src-link">European Commission</a></td>
            </tr>
            <tr>
              <td style="font-weight: 700; color: #7f1d1d;">India</td>
              <td><span class="badge-unqualified">UNQUALIFIED</span> A promised AI regulation consultation paper had still not been published at the end of November, according to a governance tracker. We could not confirm this against a government source and report it as an open question, not a finding. <a href="https://purplemirror.substack.com/p/eu-asia-pacific-ai-governance-and" target="_blank" rel="noopener noreferrer" class="src-link">Governance tracker</a></td>
            </tr>
          </tbody>
        </table>
      </section>

      <!-- Section: INVESTMENTS · $100M AND ABOVE -->
      <section id="sec-investments" style="margin-top: 8px;">
        <div class="section-banner">
          <div class="section-banner-title">
            <span class="banner-theme-tag money">04 CAPITAL · P6</span>
            <span>INVESTMENTS · $100M AND ABOVE</span>
          </div>
          <a href="#agenda" class="jump-agenda-btn">↑ Agenda</a>
        </div>

        <div style="font-size: 10px; color: #475569; font-style: italic; margin: 4px 0;">
          Only rounds of $100M or more are reported. Valuations are excluded as a standing rule, because they can be contested by the parties.
        </div>

        <table class="regional-index-table">
          <tbody>
            <tr>
              <td style="width: 115px; font-weight: 700; color: #1e3a5f;">Isomorphic Labs<br><span style="font-weight: 500; font-size: 9.5px; color: #475569;">17 Nov · AI drug design</span></td>
              <td><strong>$5bn Series C</strong>, co-led by Greenoaks and Sequoia Capital, with Andreessen Horowitz, Alphabet, Thrive Capital, MGX, GV, CapitalG, Temasek and the UK Sovereign AI Fund listed among participants. The split between them is not disclosed. <span class="badge-unqualified">UNQUALIFIED</span> taken from a funding record; we could not open the company's own announcement. <a href="https://genztech.blog/funding-tracker/2026-11/" target="_blank" rel="noopener noreferrer" class="src-link">Funding record</a></td>
            </tr>
            <tr>
              <td style="font-weight: 700; color: #1e3a5f;">Mistral AI<br><span style="font-weight: 500; font-size: 9.5px; color: #475569;">21 Nov · France</span></td>
              <td><strong>€100M Series D</strong> from Deutsche Telekom's T.Capital Tech Fund, described as a first step toward a partnership to give German businesses and public authorities access to European AI. <a href="https://app.fundz.net/fundings/mistral-ai-funding-round-series-d-f917ad" target="_blank" rel="noopener noreferrer" class="src-link">Funding record</a></td>
            </tr>
            <tr>
              <td style="font-weight: 700; color: #1e3a5f;">Science Corp<br><span style="font-weight: 500; font-size: 9.5px; color: #475569;">17 Nov · neural interfaces</span></td>
              <td><strong>$400M Series D</strong> for brain-computer interface work combining implants with machine learning. <span class="badge-unqualified">UNQUALIFIED</span> funding record; no company announcement opened. <a href="https://genztech.blog/funding-tracker/2026-11/" target="_blank" rel="noopener noreferrer" class="src-link">Funding record</a></td>
            </tr>
            <tr>
              <td style="font-weight: 700; color: #1e3a5f;">Imagen Technologies<br><span style="font-weight: 500; font-size: 9.5px; color: #475569;">21 Nov · clinical AI</span></td>
              <td><strong>$100M</strong> for AI diagnostic imaging deployed in primary care. <span class="badge-unqualified">UNQUALIFIED</span> funding record only. <a href="https://genztech.blog/funding-tracker/2026-11/" target="_blank" rel="noopener noreferrer" class="src-link">Funding record</a></td>
            </tr>
            <tr>
              <td style="font-weight: 700; color: #1e3a5f;">Altair Semiconductor<br><span style="font-weight: 500; font-size: 9.5px; color: #475569;">26 Nov · Israel</span></td>
              <td><strong>$100M Series A</strong> led by Maverick Silicon with Pitango participating, for low-power connectivity silicon, following a 2026 spin-out from Sony. <a href="https://aifundingtracker.com/ai-funding-news-november-26-2026/" target="_blank" rel="noopener noreferrer" class="src-link">Funding tracker</a></td>
            </tr>
          </tbody>
        </table>
        <div style="font-size: 9.5px; color: #475569; margin-top: 4px;">
          <strong>Why three rounds are listed.</strong> Other rounds of $100M or more were reported in this window, including in brain-computer interfaces and AI chip interconnect. We list those we could pin to a date, an amount and a named lead investor. All three above rest on funding records rather than company announcements, and are tagged accordingly.
        </div>
      </section>

      <!-- Section: INFRASTRUCTURE & CAPACITY -->
      <section id="sec-infrastructure" style="margin-top: 8px;">
        <div class="section-banner">
          <div class="section-banner-title">
            <span class="banner-theme-tag money">04 CAPITAL · P6</span>
            <span>INFRASTRUCTURE &amp; CAPACITY</span>
          </div>
          <a href="#agenda" class="jump-agenda-btn">↑ Agenda</a>
        </div>

        <table class="regional-index-table" style="margin-top: 4px;">
          <tbody>
            <tr>
              <td style="width: 115px; font-weight: 700; color: #1e3a5f;">28 Nov · Compute</td>
              <td>AMD said Microsoft had activated its first Helios rack-scale system in a research lab — liquid-cooled, 72 GPUs, 31TB of high-bandwidth memory, aimed at inference and slated for wider Azure deployment. A second AMD item describes AI models predicting memory access well enough to replace a large share of conventional memory while holding most performance, with cost savings reported across an initial server fleet. <span class="badge-unqualified">UNQUALIFIED</span> both reached us through daily briefs. <a href="https://riorundown.substack.com/p/ai-news-nov-28-2026-ai-infrastructure" target="_blank" rel="noopener noreferrer" class="src-link">Daily brief</a></td>
            </tr>
            <tr>
              <td style="font-weight: 700; color: #1e3a5f;">25–28 Nov · Demand</td>
              <td>Dell raised its fiscal 2027 revenue forecast to about $202bn, citing AI server demand. Amazon's chief executive described the company's AI business at roughly a $25bn annualised run rate. <strong>For a buyer, both point the same way: hardware lead times and cloud pricing are set in a seller's market.</strong> <span class="badge-unqualified">UNQUALIFIED</span> trade listing and daily brief rather than filings. <a href="https://dailyartifact.ai/tags/enterprise-ai" target="_blank" rel="noopener noreferrer" class="src-link">As listed</a> · <a href="https://riorundown.substack.com/p/ai-news-nov-28-2026-ai-infrastructure" target="_blank" rel="noopener noreferrer" class="src-link">Daily brief</a></td>
            </tr>
            <tr>
              <td style="font-weight: 700; color: #1e3a5f;">28 Nov · India</td>
              <td>India's national AI mission was reported to be directing subsidised compute toward inferencing rather than training, to put capacity behind deployed applications. <span class="badge-unqualified">UNQUALIFIED</span> single report; we could not open the mission's own notice. <a href="https://indiaai.gov.in/news" target="_blank" rel="noopener noreferrer" class="src-link">IndiaAI, as reported</a></td>
            </tr>
          </tbody>
        </table>
      </section>

      <!-- Section: SINCE EDITION 08 -->
      <section style="margin-top: 8px;">
        <div class="section-banner">
          <div class="section-banner-title">
            <span class="banner-theme-tag risk">03 RISK · P6</span>
            <span>SINCE EDITION 08</span>
          </div>
          <a href="#agenda" class="jump-agenda-btn">↑ Agenda</a>
        </div>

        <div style="font-size: 10.5px; line-height: 1.4; color: #1e293b; margin-top: 4px;">
          Edition 08 led on an airline publishing a position on AI agents at its checkout, and advised readers to inventory the automated clients already reaching their purchase and account flows. <strong>In this fortnight that question moved from the checkout to the payment and the plumbing.</strong> A regulator was reported to be requiring human approval for agent-initiated payments; a cloud provider shipped controls for running agents in isolation; a second vendor set a protocol deadline for its agents. <strong>Our summary:</strong> the Edition 08 inventory is the precondition for all three — you cannot approve, contain or re-platform agents you have not listed. The two banking stories that would have extended this thread furthest were dropped for want of a source we would stand behind; the register explains why. <a href="https://samonai.substack.com/p/ai-brief-november-28-2026" target="_blank" rel="noopener noreferrer" class="src-link">Daily brief</a> · <a href="https://dailyartifact.ai/tags/enterprise-ai" target="_blank" rel="noopener noreferrer" class="src-link">Vendor listings</a>
        </div>
      </section>

      <!-- Section: CAUTION NOTE -->
      <section id="sec-caution-note" style="margin-top: 8px;">
        <div class="section-banner">
          <div class="section-banner-title">
            <span class="banner-theme-tag risk">03 RISK · P6</span>
            <span>CAUTION NOTE</span>
          </div>
          <a href="#agenda" class="jump-agenda-btn">↑ Agenda</a>
        </div>

        <div style="background: #fdfcf9; border: 1px solid #dcd7ca; border-radius: 3px; padding: 7px 11px; margin-top: 4px; font-size: 10px; line-height: 1.4; color: #252f2a;">
          Verify anything you act on against its own source; every item above links to the source we used. Headlines, summaries, role tips, leadership actions and the advisory are the editor's wording, not any organisation's. Items tagged <span class="badge-unqualified">UNQUALIFIED</span> rest on trade or secondary reporting we could not trace to a first-party release — thirty-two items in this edition carry that tag, and each names the kind of source it rests on. Most of those are trade digests, funding records or daily briefing sites rather than the originating organisation; where such a source itself credits a named outlet we say so, and we did not use any of them for an adverse claim about a named company. Seven of the twenty-three sectors produced no qualifying item inside the period; each carries an earlier sourced item instead, tagged <span class="badge-before-period">BEFORE THIS PERIOD</span> with its date, and should be read as background rather than news of the fortnight. Allegations are reported as allegations and are untested. Several figures come from companies that sell into the market they measure, and we state that where it applies. This newsletter is drafted with Claude, a model made by Anthropic; Anthropic appears in this edition and is given no favourable treatment. No political statement is intended anywhere in this issue.
        </div>

        <div style="text-align: center; font-size: 10.5px; color: #1e293b; margin-top: 6px; font-weight: 500;">
          Was this edition useful? Reply on LinkedIn, or write to <a href="mailto:jay@people-prime.com" class="src-link">jay@people-prime.com</a>. · 👍
        </div>
      </section>

      <!-- Page 6 Footer -->
      <footer class="page-footer-bar">
        <div class="page-footer-left">The AI Leadership Brief · Edition 09.15 · By Jayaraman (Jay) Ganapathi, People Prime Worldwide</div>
        <div class="page-footer-right">16–30 Nov 2026 · Page 6 of 6</div>
      </footer>
    </article>

  </main>

  """ + tracking_script + """
</body>
</html>
"""

full_html = head_html + "\n" + body_html
with open('ai-newsletter-issue-09.html', 'w', encoding='utf-8') as f:
    f.write(full_html)

print("Generated ai-newsletter-issue-09.html successfully! Size:", len(full_html))
