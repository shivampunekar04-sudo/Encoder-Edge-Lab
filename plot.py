"""Draw the demo from replay CSV on stdin."""
import csv
import sys

rows = list(csv.DictReader(sys.stdin))
if len(rows) != 15:
    raise SystemExit('Expected 15 demo samples')
print('''<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="500" viewBox="0 0 1040 500">
<title>Encoder Edge Lab simulated pin capture</title>
<rect width="1040" height="500" rx="16" fill="#0c1c30"/>
<g font-family="DejaVu Sans,sans-serif" font-size="18" fill="#eef6ff">
<text x="40" y="52" font-size="32" font-weight="bold">Encoder Edge Lab</text>
<text x="990" y="50" text-anchor="end">C11  /  SIMULATED CAPTURE</text>
<text x="40" y="96" fill="#aac1dc">Two contact reversals, one forward cycle, a missed state and one reverse cycle</text>''')
for i, row in enumerate(rows):
    x = 130+i*58
    print(f'<path d="M{x} 135v284" stroke="#27405b"/><text x="{x+20}" y="448">{i}</text>')
    if i and row['skipped'] != rows[i-1]['skipped']:
        print(f'<rect x="{x}" y="135" width="58" height="284" fill="#ffb260" opacity=".16"/>')
        print(f'<text x="{x+5}" y="388" fill="#ffb260">fault</text>')
    elif int(row['event']):
        print(f'<text x="{x+15}" y="388" fill="#60eed1">{int(row["event"]):+}</text>')
for key,y,color in [('A',210,'#5ae6cf'),('B',320,'#7abaff')]:
    points = ' '.join(f'{130+(i+k)*58},{y-60*int(r[key])}' for i,r in enumerate(rows) for k in (0,1))
    print(f'<text x="42" y="{y-20}">{key}</text><polyline points="{points}" stroke="{color}" stroke-width="4" fill="none"/>')
print('<text x="40" y="388">Event</text><text x="40" y="448">Sample</text></g></svg>')
