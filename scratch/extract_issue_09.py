import fitz
import json

pdf_path = "assets/the-ai-leadership-brief-issue-09.pdf"
doc = fitz.open(pdf_path)
print(f"Total pages: {len(doc)}")

pages_data = []
all_links = []

for pno, page in enumerate(doc):
    text = page.get_text("text")
    blocks = page.get_text("blocks")
    links = page.get_links()

    formatted_blocks = []
    for b in blocks:
        formatted_blocks.append({
            "bbox": [round(x, 1) for x in b[:4]],
            "text": b[4].strip()
        })

    page_links = []
    for l in links:
        txt = page.get_text("text", clip=l["from"]).strip().replace("\n", " ")
        uri = l.get("uri")
        page_links.append({
            "from": [round(x, 1) for x in l["from"]],
            "text": txt,
            "uri": uri,
            "page": l.get("page")
        })
        if uri:
            all_links.append({"page": pno + 1, "text": txt, "uri": uri, "from": [round(x, 1) for x in l["from"]]})

    pages_data.append({
        "page": pno + 1,
        "text": text,
        "blocks": formatted_blocks,
        "links": page_links
    })

with open("scratch/issue_09_parsed.json", "w", encoding="utf-8") as f:
    json.dump(pages_data, f, indent=2, ensure_ascii=False)

with open("scratch/issue_09_links.json", "w", encoding="utf-8") as f:
    json.dump(all_links, f, indent=2, ensure_ascii=False)

print(f"Extracted {len(all_links)} external links across {len(doc)} pages.")

# Extract exact cartoon bounding box from Page 1 using drawings
p1 = doc[0]
drawings = p1.get_drawings()
boxes = [d['rect'] for d in drawings if 95 < d['rect'].y0 < 175 and d['rect'].x1 < 290 and (d['rect'].x1 - d['rect'].x0) > 50]
for d in drawings:
    r = d['rect']
    if 90 < r.y0 < 185 and r.x1 < 295 and (r.x1 - r.x0) > 100:
        print("Cartoon candidate box:", [round(x, 1) for x in r], "fill=", d.get("fill"), "color=", d.get("color"))

# Let's render exact cartoon frame (around x=34 to 284, y=105 to 180)
# First inspect blocks near cartoon
for b in p1.get_text('blocks'):
    if b[1] < 200 and b[0] < 300:
        print("Text block:", [round(x, 1) for x in b[:4]], repr(b[4].strip()))
