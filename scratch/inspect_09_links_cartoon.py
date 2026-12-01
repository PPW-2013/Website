import fitz, json

doc = fitz.open("assets/the-ai-leadership-brief-issue-09.pdf")
p1 = doc[0]
for d in p1.get_drawings():
    r = [round(x, 1) for x in d['rect']]
    if 105 < r[1] < 180 and r[0] < 300 and (r[2] - r[0]) > 200:
        print("Box:", r, "fill=", d.get('fill'), "color=", d.get('color'))

# Also render the cartoon box around [34, 114, 285, 175]
# Let's check exact drawings around 114..176
rects = [d['rect'] for d in p1.get_drawings() if 110 <= d['rect'].y0 <= 178 and d['rect'].x1 <= 300]
if rects:
    min_x = min(r.x0 for r in rects)
    min_y = min(r.y0 for r in rects)
    max_x = max(r.x1 for r in rects)
    max_y = max(r.y1 for r in rects)
    print("Cartoon bounds:", min_x, min_y, max_x, max_y)
    clip = fitz.Rect(min_x - 2, min_y - 2, max_x + 2, max_y + 2)
    pix = p1.get_pixmap(clip=clip, dpi=300)
    pix.save("assets/newsletters/issue-09-cartoon-exact.png")
    print("Saved assets/newsletters/issue-09-cartoon-exact.png", pix.width, pix.height)

with open("scratch/issue_09_parsed.json", "r", encoding="utf-8") as f:
    pages = json.load(f)

with open("scratch/issue_09_links_by_page.txt", "w", encoding="utf-8") as out:
    for p in pages:
        out.write(f"=== PAGE {p['page']} ===\n")
        for l in p["links"]:
            if l.get("uri"):
                out.write(f"  {l['from']}: [{l['text']}] -> {l['uri']}\n")
print("Wrote scratch/issue_09_links_by_page.txt")
