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
                '| Time | Stop | Address | Place & directions | Notes |',
                '| --- | --- | --- | --- | --- |'])
    for s in day['stops']:
        links=[]
        if s.get('how'):
            links.append(s['how'])
        if s.get('key'):
            links.extend([f'[Apple Maps]({s["apple"]})',f'[Google Maps]({s["google"]})'])
        if s.get('citymapper'):
            links.append(f'[Citymapper]({s["citymapper"]})')
        notes=' '.join(filter(None,[s['note'],*s['tips']]))
        if s.get('tiktok'):
            notes+=f' [Portnoy TikTok]({s["tiktok"]}).'
        for label,url in s.get('contact_links',[]):
            notes+=f' [{label}]({url}).'
        for o in s.get('options',[]):
            notes+=f' **{o["place_name"]}** — {o["addr"]}. {o["note"]} [Apple Maps]({o["apple"]}) · [Google Maps]({o["google"]}).'
        out.append(f'| {s["time"]} | {s["label"]} | {s["addr"]} | {" · ".join(links)} | {notes} |')
out.extend(['','## Portnoy Pizza Picks (One Bite 9.2–9.3)','',
            '| Score | Spot | Area | Address | Links | Notes & getting there |',
            '| --- | --- | --- | --- | --- | --- |'])
for s in g['g']['pizza_stops']:
    links=[f'[TikTok Review]({s["tiktok"]})',f'[Apple Maps]({s["apple"]})',f'[Google Maps]({s["google"]})',f'[Citymapper]({s["citymapper"]})']
    notes=f'{s["note"]} {s["how"]}'
    for label,url in s.get('contact_links',[]):
        notes+=f' [{label}]({url}).'
    out.append(f'| {s["score"]} | {s["label"]} | {s["time"]} | {s["addr"]} | {" · ".join(links)} | {notes} |')
out.extend(['','## Booked and reserved',''])
out.extend(f'- {name}: {details}' for name,details in booking['DONE'])
open('nyc-trip-brief-for-claude.md','w').write('\n'.join(out)+'\n')
print('ok',len(out))
