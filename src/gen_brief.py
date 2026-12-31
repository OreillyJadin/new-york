import runpy, io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    g=runpy.run_path('build_days.py')
data,TITLES=g['data'],g['TITLES']
booking=g['t']
out=[
 '# NYC trip brief (Dec 31, 2026 to Jan 4, 2027)',
 '',
 'The final itinerary. Blank times are flexible; question marks indicate tentative stops.',
 '',
 '## Hotels',
]
out.extend(f'- {name}: {dates}' for name,dates in booking['HOTELS'])
for day,title in zip(data,TITLES):
    out.extend(['',f'## {day["name"]} · {title}','',
                '| Time | Stop | Address | Directions | Notes |',
                '| --- | --- | --- | --- | --- |'])
    for s in day['stops']:
        directions=f'[{s["how"]}]({s["google"]}) · [Citymapper]({s["citymapper"]})' if s.get('google') else ''
        notes=' '.join(filter(None,[s['note'],*s['tips']]))
        out.append(f'| {s["time"]} | {s["label"]} | {s["addr"]} | {directions} | {notes} |')
out.extend(['','## Booked and reserved',''])
out.extend(f'- {name}: {details}' for name,details in booking['DONE'])
open('nyc-trip-brief-for-claude.md','w').write('\n'.join(out)+'\n')
print('ok',len(out))
