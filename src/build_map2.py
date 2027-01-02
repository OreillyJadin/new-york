import json, math, html, runpy
from urllib.parse import quote, urlencode
HINTS=runpy.run_path('hints.py')['H']
C=json.load(open('map-coords.json')); geo=json.load(open('boroughs.geojson'))
MANHATTAN='Hilton Garden Inn New York Times Square South, 326 W 37th St, New York, NY 10018'
BROOKLYN='Hampton Inn Brooklyn Downtown, 125 Flatbush Ave Ext, Brooklyn, NY 11201'
MACYS="Macy's Herald Square, 151 W 34th St, New York, NY 10001"
GRAND_CENTRAL='Grand Central Terminal, 89 E 42nd St, New York, NY 10017'
GOLDEN_HOF='Golden HOF - Korean Bar & Grill, 16 W 48th St, New York, NY 10036'
LAZZARAS="Lazzara's Pizza Cafe, 221 W 38th St #2, New York, NY 10018"
LGA_B='LaGuardia Airport Terminal B, Central Terminal Dr, Queens, NY 11371'
NUULY='Drop off Nuuly bag at CVS (UPS Access Point)'
DINNER='Casual dinner options'
BILLS="Bill's Bar & Burger, 16 W 51st St, New York, NY 10019"
APOLLO='Apollo Bagels Tribeca'
OPTIONS={
    APOLLO:[
        ("Zucker's Bagels, 143 Chambers St, New York, NY 10007", 'Quick backup if Apollo is closed or the line is long.'),
    ],
    DINNER:[
        (BILLS, 'Burgers a block from Radio City. Confirmed Jan 1 hours: 10:30am–11pm.'),
        ("Pig 'N' Whistle Public House, 58 W 48th St, New York, NY 10036", 'Cozy Irish pub about 3 min from Radio City. Check New Year’s Day hours before heading over.'),
        ('Ippudo Westside, 321 W 51st St, New York, NY 10019', 'Closed on Jan 1. The ramen shop closed this location and plans to reopen at 325 W 51st St in spring 2027.'),
    ],
}
# (stop key or None for plans without a fixed location, time, short label, note)
D=[
 [
  (LGA_B, '~11:00am', 'Land at LaGuardia Terminal B', 'Southwest arrives at Terminal B. Allow ~20–30 min to collect your one checked bag before heading to the Hilton.'),
  (MANHATTAN, '', 'Hilton Garden Inn Times Square South', 'Dec 31 to Jan 3.'),
  ('Abercrombie & Fitch, 668 5th Ave, New York, NY 10103', '~12:15pm', 'Abercrombie & Fitch', 'Head here now, before lunch.'),
  (MACYS, '', "Macy's windows", ''),
  ('Stella 34 Trattoria, 151 W 34th St, New York, NY 10001', '1:30pm', 'Stella 34 Trattoria', "In Macy's. Booked."),
  ('Swarovski, 680 5th Ave, New York, NY 10019', '', 'Swarovski', 'Optional stop at the Fifth Avenue flagship at 54th St for the second-floor Nespresso café.'),
  ('Louis Vuitton Trunk, 737 5th Ave, New York, NY 10022', '', 'Louis Vuitton building', ''),
  ('Bergdorf Goodman, 754 5th Ave, New York, NY 10019', '', 'Bergdorf Goodman', ''),
  ('The Plaza, 768 5th Ave, New York, NY 10019', '', 'The Plaza', ''),
  ('Gapstow Bridge, Central Park, New York, NY 10019', '', 'Gapstow Bridge & The Pond', 'See the stone bridge from Home Alone 2 just inside Central Park by The Plaza.'),
  (MANHATTAN, '4:30pm', 'Back to the hotel', 'Be back by 4:30pm to change.'),
  ('Bond 45, 221 W 46th St, New York, NY 10036', '6:30pm', 'Bond 45', '14 min walk from the hotel.'),
 ],
 [
  ('Apollo Bagels, 121 Reade St, New York, NY 10013', '', APOLLO, ''),
  ('Blank Street Coffee, 125 Church St, New York, NY 10007', '', 'Blank Street Coffee', 'At Murray St.'),
  ('NYC Ferry Battery Park City Landing, Vesey St, New York, NY 10282', '', 'NYC Ferry to St. George 🗽', 'New Year’s Day holiday service: departs Battery Park City / Vesey St every 48 min (11:30am, 12:18pm, 1:06pm).'),
  ('St. George Ferry Terminal, 1 Bay St, Staten Island, NY 10301', '', 'St. George Ferry Terminal', 'Transfer to the Staten Island Ferry.'),
  ('Whitehall Terminal (Staten Island Ferry), 4 South St, New York, NY 10004', '', 'Staten Island Ferry 🗽', 'New Year’s Day holiday service: departs St. George for Whitehall every 30 min on the :00 and :30. Free, 25 min ride.'),
  ('New York Stock Exchange, 11 Wall St, New York, NY 10005', '', 'Wall Street walk?', ''),
  ('Canal St & Centre St, Chinatown, New York, NY 10013', '', 'Chinatown / Canal Street', 'Lunch in Chinatown: try Jin Mei Dumpling, Yi Ji Shi Mo, or Nom Wah Tea Parlor. Check New Year’s Day hours before heading over. Purse shopping along Canal Street — bring a little cash for haggling.'),
  ('Prince St & Broadway, SoHo, New York, NY 10012', '', 'SoHo shopping', 'Go straight to dinner; no hotel stop.'),
  (BILLS, '5:00pm', DINNER, 'Pick a casual dinner before the Rockettes. The itinerary’s Citymapper links go via Bill’s Bar & Burger.'),
  ('Radio City Music Hall, 1260 6th Ave, New York, NY 10020', '7:00pm', 'Rockettes at Radio City', 'Booked.'),
  ('Saks Fifth Avenue, 611 5th Ave, New York, NY 10022', '~8:30pm', 'Saks Fifth Avenue Holiday Light Show', "Saks is between 49th and 50th streets. Shows run every 10 min from 5pm to 11pm. Best view is from Rockefeller Center’s Channel Gardens across Fifth Ave."),
 ],
 [
  ('Liberty Bagels, 260 W 35th St, New York, NY 10001', '', 'Liberty Bagels', ''),
  ('The Rink at Rockefeller Center, W 49th St between Fifth and Sixth Aves, New York, NY 10020', '9:00am', 'Rockefeller Rink', 'Booked.'),
  ('National 9/11 Memorial & Museum, 180 Greenwich St, New York, NY 10007', '11:00am', '9/11 Memorial & Museum', 'Booked.'),
  (GOLDEN_HOF, '1:30pm', 'GOF 🥞🥞', 'Reservation at Golden HOF - Korean Bar & Grill, Golden Diner’s sister restaurant known for honey butter pancakes.'),
  ('SUMMIT One Vanderbilt, 45 E 42nd St, New York, NY 10017', '4:00pm', 'SUMMIT One Vanderbilt', 'Booked for sunset.'),
  (GRAND_CENTRAL, '', 'Grand Central Terminal', ''),
  ('Magnolia Bakery, Grand Central Terminal Lower Dining Concourse, 89 E 42nd St, New York, NY 10017', '', 'Magnolia Bakery?', 'Optional stop for banana pudding or a cupcake inside Grand Central.'),
  ('Bryant Park Winter Village, 42nd St & 6th Ave, New York, NY 10018', '', 'Bryant Park Winter Village', 'Allow 25–40 min for the Holiday Shops and a warm drink. The shops are open through Sunday, Jan 3.'),
  (LAZZARAS, '', "Lazzara's Pizza Cafe", 'Dinner. Saturday hours: noon–10pm. Call ahead to ask about a table or ordering for pickup. Dave Portnoy’s One Bite score: 9.3.'),
  (MANHATTAN, '', 'Back to the hotel', ''),
  (None, '', 'Meet Jackson and Noell for drinks', ''),
  ("Frosty's Christmas Bar, 1604 Broadway, New York, NY 10019", '9:15pm', "Frosty's!", ''),
  ('The Carnegie Club, 156 W 56th St, New York, NY 10019', '12:30am', 'The Carnegie Club 🍷', 'After midnight, early Sunday.'),
  (MANHATTAN, '', 'Back to the hotel', ''),
 ],
 [
  (MANHATTAN, '7:30am', 'Leave Hilton Garden Inn Times Square South', 'Check out and leave bags at the bell desk before heading to Mass, or leave them in the room if the hotel confirms you can check out after coffee.'),
  ("St. Patrick's Cathedral, 5th Ave between E 50th and E 51st Sts, New York, NY 10022", '8:00am', "Mass at St. Patrick's Cathedral", 'Free public restroom next door in the Olympic Tower public atrium (645 5th Ave; enter from East 51st St).'),
  ('Lotte New York Palace, 455 Madison Ave, New York, NY 10022', '', 'Lotte New York Palace courtyard tree', 'Quick exterior photo stop after Mass; see the tree from Madison Ave if the courtyard is closed.'),
  ("Ralph's Coffee, 630 5th Ave, New York, NY 10111", '', "Ralph's Coffee", ''),
  (MANHATTAN, '~10:00am', 'Pick up bags at Hilton Garden Inn Times Square South', 'Pick up bags after coffee and finish checkout if needed. You’re still in Midtown, so you can go straight to Brooklyn with your bags instead of carrying them to Mass and coffee.'),
  (BROOKLYN, '', 'Drop bags at Hampton Inn Brooklyn Downtown', 'Ask the front desk to hold your bags if the room isn’t ready yet.'),
  ("Juliana's Pizza, 19 Old Fulton St, Brooklyn, NY 11201", '', "Juliana's Pizza", ''),
  ('Brooklyn Bridge Park, Brooklyn, NY 11201', '', 'Brooklyn Bridge Park', ''),
  ('Pebble Beach, 65 Plymouth St, Brooklyn, NY 11201', '~4:15pm', 'Pebble Beach', 'Arrive by about 4:15pm and stay for sunset around 4:41pm.'),
  (BROOKLYN, '', 'Back to Hampton Inn Brooklyn Downtown', 'Walk back after sunset to check in and freshen up before taking the Nuuly bag to CVS on your way to dinner. You’re here overnight.'),
  ('CVS Pharmacy, 218 Myrtle Ave, Brooklyn, NY 11201', '~6:15pm', NUULY, 'Prepaid UPS return bag. Open 8am–9pm Sunday — quick stop on the way to Fraunces Tavern.'),
  ('Fraunces Tavern, 54 Pearl St, New York, NY 10004', '7:00pm', 'Fraunces Tavern', 'Booked.'),
 ],
 [
  (BROOKLYN, '7:15am', 'Leave Hampton Inn Brooklyn Downtown', 'For 3 suitcases and 2 backpacks, reserve UberXL the night before (Uber Reserve) or request it 10–15 min before leaving. Alternatively, ask the front desk the night before to arrange an SUV/minivan taxi or car service, or check Curb for a suitable advance booking. Yellow cabs are less plentiful here than in Midtown, so don’t rely on a street hail. Skip the subway and Uber Shuttle: the LGA shuttle pickups are in Manhattan, not Downtown Brooklyn.'),
  (LGA_B, '', 'Southwest bag drop at Terminal B', 'Aim to reach Terminal B by about 8:00am, with extra time for traffic, dropping one checked bag and clearing security.'),
  (LGA_B, '10:30am', 'Flight home', 'Southwest · Terminal B. After security, grab a bagel at Zaro’s Family Bakery or a hot breakfast at Junior’s (both in the Level 4 Food Hall). Near Gate 47, get coffee and a pastry at Irving Farm Coffee Roasters or sit down for breakfast at Il Viaggio if time allows. Check your gate and boarding time first.'),
 ],
]
LAT0,LAT1,LON0,LON1=40.625,40.782,-74.085,-73.862
K=math.cos(math.radians(40.72)); W=1000; H=round(W*(LAT1-LAT0)/((LON1-LON0)*K))
def xy(lat,lon): return ((lon-LON0)/(LON1-LON0)*W, (LAT1-lat)/(LAT1-LAT0)*H)
paths=[]
for f in geo['features']:
    g=f['geometry']; polys=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
    for poly in polys:
        ring=poly[0]
        if len(ring)<20: continue
        step=max(1,len(ring)//400)
        paths.append('M'+' L'.join('%.1f,%.1f'%xy(la,lo) for lo,la in ring[::step])+' Z')
COL=['#2563eb','#db2777','#059669','#d97706','#6b7280']
NAMES=['Thu Dec 31','Fri Jan 1','Sat Jan 2','Sun Jan 3','Mon Jan 4']
TITLES=['Arrival, Fifth Avenue shopping and NYE', "Ferries, Chinatown, SoHo and the Rockettes", 'Skating, sunset and a night out', 'Mass, then Brooklyn', 'LaGuardia Terminal B and the flight home']
def hav(a,b):
    la1,lo1,la2,lo2=map(math.radians,[a[0],a[1],b[0],b[1]])
    h=math.sin((la2-la1)/2)**2+math.cos(la1)*math.cos(la2)*math.sin((lo2-lo1)/2)**2
    return 2*6371*math.asin(math.sqrt(h))
FERRY={('NYC Ferry to St. George 🗽','St. George Ferry Terminal'):'NYC Ferry, about 20 min',('St. George Ferry Terminal','Staten Island Ferry 🗽'):'Staten Island Ferry, about 25 min, free'}
DAY_ORIGINS={1:MANHATTAN}
APPLE_PLACE_IDS={
    'Apollo Bagels, 121 Reade St, New York, NY 10013':'I29BED07F4C70E742',
    'Blank Street Coffee, 125 Church St, New York, NY 10007':'I2880015D170DA750',
    "Zucker's Bagels, 143 Chambers St, New York, NY 10007":'IE5539B826459A6D1',
    GOLDEN_HOF:'IBC742916EFD24D41',
    LAZZARAS:'I68B769C87BC93945',
    "Angelo's Coal Oven Pizzeria, 117 W 57th St, New York, NY 10019":'IF5FF3DC5F6A00288',
    "John's of Bleecker Street, 278 Bleecker St, New York, NY 10014":'I1550B713C90A7EF2',
    'Ceres, 164 Mott St, New York, NY 10013':'I3ED5ECA0C7AF3EB2',
    "Luigi's Pizza, 686 5th Ave, Brooklyn, NY 11215":'I2482E3D228650754',
    'Lucali, 575 Henry St, Brooklyn, NY 11231':'I489A4573AE22CBCA',
}
GOOGLE_PLACE_URLS={
    GOLDEN_HOF:'https://www.google.com/maps/search/?api=1&query=Golden+HOF+-+Korean+Bar+%26+Grill%2C+16+W+48th+St%2C+New+York%2C+NY+10036&query_place_id=ChIJc6vecABZwokRBHqMFj4UsbY',
    LAZZARAS:'https://www.google.com/maps/place/Lazzara%27s+Pizza+Cafe/@40.754012,-73.989521,17z/data=!3m1!4b1!4m6!3m5!1s0x89c2594fa90b2c01:0x64636a9cb208202!8m2!3d40.754012!4d-73.989521!16s%2Fg%2F1tf16sz1',
}
TIKTOK_LINKS={
    LAZZARAS:'https://www.tiktok.com/@one_bite_pizza_reviews/video/7445072904062045470',
    "Angelo's Coal Oven Pizzeria, 117 W 57th St, New York, NY 10019":'https://www.tiktok.com/@one_bite_pizza_reviews/video/7631372485375610143',
    "John's of Bleecker Street, 278 Bleecker St, New York, NY 10014":'https://www.tiktok.com/@one_bite_pizza_reviews/video/7631671830352268575',
    'Ceres, 164 Mott St, New York, NY 10013':'https://www.tiktok.com/@stoolpresidente/video/7504075128779705646',
    'Lucali, 575 Henry St, Brooklyn, NY 11231':'https://www.tiktok.com/@stoolpresidente/video/7694782859885808910',
    "Luigi's Pizza, 686 5th Ave, Brooklyn, NY 11215":'https://www.tiktok.com/@portnoy.pizza.passion/video/7320428033637240106',
}
CONTACT_LINKS={
    LAZZARAS:[('Call (212) 944-7792','tel:+12129447792'),('OpenTable','https://www.opentable.com/restaurant/profile/112417')],
    "Angelo's Coal Oven Pizzeria, 117 W 57th St, New York, NY 10019":[('Call (212) 333-4333','tel:+12123334333')],
    "John's of Bleecker Street, 278 Bleecker St, New York, NY 10014":[('Call (212) 243-1680','tel:+12122431680')],
    'Lucali, 575 Henry St, Brooklyn, NY 11231':[('Call (718) 858-4086','tel:+17188584086')],
    "Luigi's Pizza, 686 5th Ave, Brooklyn, NY 11215":[('Call (718) 499-3857','tel:+17184993857')],
}
PORTNOY_SPOTS=[
    dict(key=LAZZARAS,label="Lazzara's Pizza Cafe",score='9.3',area='Midtown · Sat Jan 2 dinner',
         note="Already on Saturday's dinner plan — square Sicilian pies in a cozy 2nd-floor spot. Sat noon–10pm (closed Sun).",
         from_key=MANHATTAN,from_label='Hilton Garden Inn',
         how='About 4 min walk from the Hilton (or 8 min walk from Bryant Park Winter Village).'),
    dict(key="Angelo's Coal Oven Pizzeria, 117 W 57th St, New York, NY 10019",label="Angelo's Coal Oven Pizzeria",score='9.3',area='Midtown · Near Carnegie Club & Rockefeller',
         note='Crispy coal-oven thin-crust pies right near Saturday evening stops. Sat 11:30am–11pm, Sun 11:30am–10pm.',
         from_key=MANHATTAN,from_label='Hilton Garden Inn',
         how='2 min walk from The Carnegie Club, 8–10 min walk from Rockefeller Center / Central Park, or 18 min walk from the Hilton.'),
    dict(key="John's of Bleecker Street, 278 Bleecker St, New York, NY 10014",label="John's of Bleecker Street",score='9.3',area='West Village · 10 min subway from Hilton',
         note='Iconic 1929 coal-fired brick-oven spot. Whole pies only (no slices). Sat 11:30am–11pm, Sun 11:30am–10pm.',
         from_key=MANHATTAN,from_label='Hilton Garden Inn',
         how='A/C/E train from 34 St–Penn Station to W 4 St–Wash Sq (~10 min, then 5 min walk), or 1 train to Christopher St. Also direct A/C from Downtown Brooklyn.'),
    dict(key='Ceres, 164 Mott St, New York, NY 10013',label='Ceres',score='9.2',area='Nolita · Easy subway from Midtown or DUMBO',
         note='Ultra-crisp, thin-crust pies — go earlier in the day since lines build and they can sell out. Sat 11am–9:30pm, Sun 11am–9pm.',
         from_key=MANHATTAN,from_label='Hilton Garden Inn',
         how='B/D/F/M train from Bryant Park or Rockefeller to Broadway–Lafayette or Grand St (~12 min), or direct F train from York St (DUMBO) / Jay St–MetroTech.'),
    dict(key='Lucali, 575 Henry St, Brooklyn, NY 11231',label='Lucali',score='9.3',area='Carroll Gardens · 10 min from Hampton Inn',
         note='Legendary thin-crust pies and calzones. Cash only, BYOB, no online reservations — line up in person around 3:30–4pm for the evening waitlist. Sat 5–11pm, Sun 5–10pm.',
         from_key=BROOKLYN,from_label='Hampton Inn Brooklyn Downtown',
         how='About 10 min Uber from Hampton Inn Brooklyn Downtown, or F train from Jay St–MetroTech to Carroll St (~15 min).'),
    dict(key="Luigi's Pizza, 686 5th Ave, Brooklyn, NY 11215",label="Luigi's Pizza",score='9.3',area='Park Slope · Saturday only (closed Sun)',
         note='Classic 1973 NY slice shop, fast walk-in with no reservation needed. Open Sat 11am–9:30pm — closed Sunday.',
         from_key=BROOKLYN,from_label='Hampton Inn Brooklyn Downtown',
         how='R train from Jay St–MetroTech or DeKalb Ave to Prospect Ave (~15 min), or R train from 34 St–Herald Sq (~30 min). Saturday only.'),
]
def place_details(key):
    lat,lon=C[key]
    name,addr=key.split(', ',1)
    place_id=APPLE_PLACE_IDS.get(key)
    apple_params=dict(ll=f'{lat},{lon}',q=name)
    if key==GOLDEN_HOF:
        apple_params['place-id']=place_id
    apple=f'place?place-id={place_id}' if place_id and key!=GOLDEN_HOF else '?'+urlencode(apple_params,quote_via=quote)
    google=urlencode(dict(api=1,query=key),quote_via=quote)
    return dict(lat=lat,lon=lon,place_name=name,addr=addr,
                apple=f'https://maps.apple.com/{apple}',
                google=GOOGLE_PLACE_URLS.get(key,f'https://www.google.com/maps/search/?{google}'))

def citymapper_link(a,b):
    origin=f'{a["lat"]},{a["lon"]}'; destination=f'{b["lat"]},{b["lon"]}'
    query=urlencode(dict(startcoord=origin,startname=a['label'],endcoord=destination,endname=b['label']),quote_via=quote)
    return f'https://citymapper.com/directions?{query}'

def provider_link(provider, label, url):
    return f'<a class="provider-link {provider}" href="{html.escape(url)}" target="_blank" rel="noopener">{label}</a>'

def place_map_links(s):
    if not s.get('apple'):
        return ''
    links=provider_link('apple','Apple Maps',s['apple'])+provider_link('google','Google Maps',s['google'])
    return f'<div class="place-actions" role="group" aria-label="Open in maps"><span class="action-label">Open in maps</span><div class="provider-links">{links}</div></div>'

def tiktok_actions(s):
    url=s.get('tiktok')
    if not url:
        return ''
    return f'<div class="place-actions" role="group" aria-label="Portnoy TikTok review"><span class="action-label">Portnoy review</span><div class="provider-links">{provider_link("tiktok","Watch on TikTok",url)}</div></div>'

def contact_actions(s):
    links=s.get('contact_links')
    if not links:
        return ''
    actions=''.join(provider_link('contact',label,url) for label,url in links)
    return f'<div class="place-actions" role="group" aria-label="Call or book"><span class="action-label">Call or book</span><div class="provider-links">{actions}</div></div>'

def travel_actions(hint, citymapper):
    if not hint:
        return ''
    link=provider_link('citymapper','Citymapper',citymapper) if citymapper else ''
    return f'<div class="travel-actions" role="group" aria-label="Getting there"><span class="action-label">Getting there</span><span class="travel-hint">{hint}</span>{link}</div>'

def alternate_places(s):
    options=s.get('options')
    if not options:
        return ''
    items=''.join(
        f'<li class="alternate-place"><strong class="alternate-name">{html.escape(o["place_name"])}</strong>'
        f'<div class="place-address">{html.escape(o["addr"])}</div><p class="alternate-note">{html.escape(o["note"])}</p>'
        f'{place_map_links(o)}</li>' for o in options)
    return f'<section class="alternate-places" aria-label="Alternate places"><p class="alternate-heading">Alternate places</p><ul class="alternate-list">{items}</ul></section>'

def route_stop(di, s, previous=None, how='', citymapper=None):
    time=f' · {html.escape(s["time"])}' if s['time'] else ''
    hint=f'From {html.escape(previous["label"])}: {html.escape(how)}' if previous else ''
    tips=''.join(f'<li>{html.escape(t)}</li>' for t in s['tips'])
    return (f'<li class="route-stop" id="leg-{di}-{s["n"]}"><div class="route-meta">Stop {s["n"]}{time}</div>'
            f'<h3 class="route-name">{html.escape(s["label"])}</h3><div class="place-address">{html.escape(s["addr"])}</div>'
            + (f'<p class="route-note">{html.escape(s["note"])}</p>' if s['note'] else '')
            + (f'<ul class="route-tips">{tips}</ul>' if tips else '')
            + tiktok_actions(s)+contact_actions(s)+place_map_links(s)+travel_actions(hint,citymapper)+alternate_places(s)+'</li>')
data=[];VB=[];svg_days=[];sections=[];pad=45
for di,stops in enumerate(D):
    col=COL[di]; stops_data=[]
    for i,(k,t,lbl,note) in enumerate(stops):
        s=dict(n=i+1,key=k,time=t,label=lbl,note=note,addr='',tips=HINTS.get((di,i+1),(None,[]))[1])
        if k is not None:
            s.update(place_details(k))
        if k in CONTACT_LINKS:
            s['contact_links']=CONTACT_LINKS[k]
        if k in TIKTOK_LINKS:
            s['tiktok']=TIKTOK_LINKS[k]
        if lbl in OPTIONS:
            s['options']=[dict(note=option_note,**place_details(option_key)) for option_key,option_note in OPTIONS[lbl]]
        stops_data.append(s)
    seq=[s for s in stops_data if s['key'] is not None]
    cards=[]
    if seq:
        first=seq[0]
        if di in DAY_ORIGINS:
            origin=place_details(DAY_ORIGINS[di])
            origin['label']=origin['place_name']
            how=HINTS[(di,first['n'])][0]
            citymapper=citymapper_link(origin,first)
            first.update(how=how,citymapper=citymapper)
            cards.append(route_stop(di,first,origin,how,citymapper))
        else:
            cards.append(route_stop(di,first))
    for i in range(len(seq)-1):
        a,b=seq[i],seq[i+1]; ca=(a['lat'],a['lon']); cb=(b['lat'],b['lon'])
        km=hav(ca,cb); walk=round(km*1.3/4.8*60)
        leg=(a['label'],b['label'])
        how=HINTS.get((di,b['n']),(None,[]))[0] or FERRY.get(leg) or ('14 min walk' if b['label']=='Bond 45' else 'Same place' if km<0.05 else f'About {max(1,walk)} min walk' if walk<=25 else f'{km*0.621:.1f} mi: subway or Uber')
        citymapper=citymapper_link(a,b)
        cards.append(route_stop(di,b,a,how,citymapper))
        if b['n']==a['n']+1 or leg==('Back to the hotel',"Frosty's!"):
            b.update(how=how,citymapper=citymapper); b['from']=a['label']
    # unique places
    places={}
    for s in seq: places.setdefault((s['lat'],s['lon']),[]).append(s)
    core=[(s['lat'],s['lon']) for s in seq if not (s['lat']>40.77 and s['lon']>-73.9)] or [(s['lat'],s['lon']) for s in seq]
    xs=[xy(*c)[0] for c in core]; ys=[xy(*c)[1] for c in core]
    vx,vy=min(xs)-pad,min(ys)-pad; vw,vh=max(xs)-min(xs)+2*pad,max(ys)-min(ys)+2*pad
    side=max(vw,vh*1.2,300); vx-=(side-vw)/2; vh2=side/1.2; vy-=(vh2-vh)/2
    VB.append('%.0f %.0f %.0f %.0f'%(vx,vy,side,vh2))
    line=' '.join('%.1f,%.1f'%xy(s['lat'],s['lon']) for s in seq)
    g=[f'<g class="day" data-day="{di}"><polyline points="{line}" fill="none" stroke="{col}" stroke-width="2.5" stroke-dasharray="6 4" vector-effect="non-scaling-stroke" opacity="0.8"/>']
    for k,vis in places.items():
        x,y=xy(vis[0]['lat'],vis[0]['lon']); nums=[v['n'] for v in vis]
        lab=vis[0]['label']+' · '+', '.join(str(n) for n in nums)
        g.append(f'<g class="pin" role="button" tabindex="0" aria-label="Stop {", ".join(map(str,nums))}: {html.escape(vis[0]["label"])}" data-day="{di}" data-n="{",".join(map(str,nums))}" data-x="{x:.2f}" data-y="{y:.2f}" style="cursor:pointer"><circle cx="{x:.2f}" cy="{y:.2f}" r="5" fill="{col}" stroke="#fff" stroke-width="1.5" vector-effect="non-scaling-stroke"/><text class="num" x="{x:.2f}" y="{y:.2f}" text-anchor="middle" dominant-baseline="central" fill="#fff" font-weight="700">{nums[0]}</text><text class="lbl" x="{x:.2f}" y="{y:.2f}" fill="#0f172a" font-weight="600" stroke="#fff" stroke-linejoin="round" paint-order="stroke">{html.escape(lab)}</text></g>')
    g.append('</g>'); svg_days.append(''.join(g))
    data.append(dict(name=NAMES[di],color=col,stops=stops_data))
    sections.append(f'''<section class="a-section" id="day-{di}"><h2 class="a-section__title"><span style="display:inline-block;width:12px;height:12px;border-radius:50%;background:{col};margin-right:8px"></span>{NAMES[di]} · {TITLES[di]}</h2>
<ol class="route-stops" aria-label="{NAMES[di]} mapped stops">{"".join(cards)}</ol></section>''')
pizza_stops=[]
pizza_cards=[]
for pi,sp in enumerate(PORTNOY_SPOTS,1):
    s=dict(n=pi,key=sp['key'],time=sp['area'],label=sp['label'],score=sp['score'],note=sp['note'],tips=[],how=sp['how'])
    s.update(place_details(sp['key']))
    s['tiktok']=TIKTOK_LINKS[sp['key']]
    if sp['key'] in CONTACT_LINKS:
        s['contact_links']=CONTACT_LINKS[sp['key']]
    origin=place_details(sp['from_key']); origin['label']=sp['from_label']
    s['citymapper']=citymapper_link(origin,s)
    pizza_stops.append(s)
    pizza_cards.append(
        f'<li class="route-stop" id="pizza-{pi}"><div class="route-meta">#{pi} · {html.escape(sp["area"])}</div>'
        f'<h3 class="route-name">{html.escape(sp["label"])}<span class="pizza-score">{html.escape(sp["score"])}</span></h3>'
        f'<div class="place-address">{html.escape(s["addr"])}</div>'
        f'<p class="route-note">{html.escape(sp["note"])}</p>'
        + tiktok_actions(s)+contact_actions(s)+place_map_links(s)+travel_actions(f'From {html.escape(sp["from_label"])}: {html.escape(sp["how"])}',s['citymapper'])+'</li>'
    )
sections.append(f'''<section class="a-section" id="portnoy-pizza"><h2 class="a-section__title"><span style="display:inline-block;width:12px;height:12px;border-radius:50%;background:#b91c1c;margin-right:8px"></span>Portnoy Pizza Picks · One Bite 9.2–9.3</h2>
<p class="a-prose">Dave Portnoy’s highest-rated NYC spots near the remaining Saturday–Sunday itinerary or an easy subway ride away, each with an individual TikTok review and 1-tap Apple Maps place link.</p>
<ol class="route-stops" aria-label="Portnoy Pizza Picks">{"".join(pizza_cards)}</ol></section>''')
xs,ys=zip(*(xy(s['lat'],s['lon']) for day in data for s in day['stops'] if s['key'] is not None))
x0=min(xs)-pad;y0=min(ys)-pad;x1=max(xs)+pad;y1=max(ys)+pad
side=max(x1-x0,(y1-y0)*1.2);x0-=(side-(x1-x0))/2;hh=side/1.2;y0-=(hh-(y1-y0))/2
ALLVB='%.0f %.0f %.0f %.0f'%(x0,y0,side,hh)
PARK='<polygon points="%s" fill="#bbf7d0" stroke="#86efac" vector-effect="non-scaling-stroke"/>'%' '.join('%.1f,%.1f'%xy(a,b) for a,b in [(40.7681,-73.9819),(40.7642,-73.9730),(40.7968,-73.9493),(40.8006,-73.9582)])
NB=[('Central Park',40.772,-73.968),('Midtown',40.757,-73.998),('SoHo',40.7235,-74.004),('Chinatown',40.7155,-73.9985),('Lower East Side',40.7175,-73.984),('Financial District',40.7065,-74.0085),('DUMBO',40.7045,-73.984),('Brooklyn Heights',40.6965,-73.9945),('Downtown Brooklyn',40.6905,-73.984)]
BIG=[('MANHATTAN',40.775,-73.975),('BROOKLYN',40.668,-73.955),('QUEENS',40.745,-73.895),('STATEN ISLAND',40.632,-74.072),('HUDSON RIVER',40.745,-74.035),('EAST RIVER',40.738,-73.966)]
nb=''.join('<text class="nb" x="%.1f" y="%.1f" fill="#64748b" font-style="italic" text-anchor="middle">%s</text>'%(*xy(la,lo),t) for t,la,lo in NB)
big=''.join('<text class="big" x="%.1f" y="%.1f" fill="#94a3b8" letter-spacing="2" text-anchor="middle">%s</text>'%(*xy(la,lo),t) for t,la,lo in BIG)
btns='<button type="button" class="daybtn" data-day="all" data-vb="%s">All days</button>'%ALLVB+''.join(f'<button type="button" class="daybtn" data-day="{i}" data-vb="{VB[i]}"><span class="dot" style="background:{COL[i]}"></span>{NAMES[i]}</button>' for i in range(5))
body=f'''<section class="a-section">
<p class="a-prose">Pick a day to zoom in and label the mapped stops. Drag to move the map; use + and −, double-tap, or pinch to zoom in on crowded spots like DUMBO. <strong>Tap any pin</strong> for its time, address and directions when available. Pin numbers match the itinerary, which also includes plans without a fixed location.</p>
<div class="daybar" role="group" aria-label="Choose a day">{btns}</div>
<figure class="a-panel mapfig"><div class="zoomctl" role="group" aria-label="Zoom"><button type="button" id="zin" aria-label="Zoom in">+</button><button type="button" id="zout" aria-label="Zoom out">−</button><button type="button" id="zreset" aria-label="Reset view">⟲</button></div><svg id="tripmap" viewBox="{VB[0]}" role="img" aria-label="Map of Manhattan and Brooklyn with trip stops" preserveAspectRatio="xMidYMid meet">
<rect x="-2000" y="-2000" width="5000" height="5000" fill="#dbeafe"/><g fill="#f8fafc" stroke="#94a3b8" stroke-width="0.8">{''.join(f'<path d="{p}" vector-effect="non-scaling-stroke"/>' for p in paths)}</g>{PARK}<g class="tiles"></g>{big}{nb}{''.join(svg_days)}</svg><div class="mapattr">Map © OpenStreetMap contributors</div></figure>
<div id="stopinfo" class="a-panel stopinfo" aria-live="polite"><p class="a-section__note">Tap a pin to see details here.</p></div>
</section><hr>
{'<hr>'.join(sections)}
<script>'''+open('tiles.js').read()+f'''</script>
<script id="tripdata" type="application/json">{json.dumps(data)}</script>
<script>
(function(){{
var T=JSON.parse(document.getElementById('tripdata').textContent);
var svg=document.getElementById('tripmap'),info=document.getElementById('stopinfo'),cur='0';
var btns=document.querySelectorAll('.daybtn');
function esc(s){{return String(s).replace(/[&<>"]/g,function(c){{return {{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}}[c];}});}}
function layout(){{
  var vb=svg.viewBox.baseVal,w=svg.getBoundingClientRect().width||800,s=vb.width/w;
  var r=(w<500?9:10)*s,fs=(w<500?10:12)*s,boxes=[];
  svg.querySelectorAll('.nb').forEach(function(t){{t.setAttribute('font-size',(11*s).toFixed(2));t.style.display=cur==='all'?'none':'';}});
  svg.querySelectorAll('.big').forEach(function(t){{t.setAttribute('font-size',(13*s).toFixed(2));}});
  var pins=[].slice.call(svg.querySelectorAll('g.day:not([style*="none"]) .pin'));
  pins.forEach(function(p){{var x=+p.dataset.x,y=+p.dataset.y;boxes.push([x-r,y-r,x+r,y+r]);}});
  pins.forEach(function(p){{
    var x=+p.dataset.x,y=+p.dataset.y,c=p.querySelector('circle'),n=p.querySelector('.num'),l=p.querySelector('.lbl');
    var all=cur==='all';c.setAttribute('r',(all?0.75*r:r).toFixed(2));n.setAttribute('font-size',((all?0.75:1)*fs*0.95).toFixed(2));
    l.style.display=all?'none':'';if(all)return;
    l.setAttribute('font-size',fs.toFixed(2));l.setAttribute('stroke-width',(3*s).toFixed(2));
    var tw=l.textContent.length*fs*0.56,th=fs*1.1,g=r+3*s;
    var cand=[[x+g,y+fs*0.35,'start',x+g,y-th/2,x+g+tw,y+th/2],[x-g,y+fs*0.35,'end',x-g-tw,y-th/2,x-g,y+th/2],[x,y-g-fs*0.25,'middle',x-tw/2,y-g-th,x+tw/2,y-g],[x,y+g+fs*0.9,'middle',x-tw/2,y+g,x+tw/2,y+g+th],
      [x+g,y-g,'start',x+g,y-g-th,x+g+tw,y-g],[x+g,y+g+fs*0.7,'start',x+g,y+g,x+g+tw,y+g+th],[x-g,y-g,'end',x-g-tw,y-g-th,x-g,y-g],[x-g,y+g+fs*0.7,'end',x-g-tw,y+g,x-g,y+g+th]];
    var far=cand.map(function(c){{var dx=(c[3]+c[5])/2-x,dy=(c[4]+c[6])/2-y;return [c[0]+dx*0.9,c[1]+dy*0.9,c[2],c[3]+dx*0.9,c[4]+dy*0.9,c[5]+dx*0.9,c[6]+dy*0.9];}});cand=cand.concat(far);
    var pick=cand[0];
    for(var i=0;i<cand.length;i++){{var b=cand[i].slice(3),hit=boxes.some(function(o){{return b[0]<o[2]&&b[2]>o[0]&&b[1]<o[3]&&b[3]>o[1];}});if(!hit){{pick=cand[i];break;}}}}
    l.setAttribute('x',pick[0].toFixed(2));l.setAttribute('y',pick[1].toFixed(2));l.setAttribute('text-anchor',pick[2]);boxes.push(pick.slice(3));
  }});
}}
function show(d){{
  cur=d;svg.querySelectorAll('g.day').forEach(function(g){{g.style.display=(d==='all'||g.dataset.day===d)?'':'none';}});
  btns.forEach(function(b){{var on=b.dataset.day===d;b.setAttribute('aria-pressed',String(on));if(on)svg.setAttribute('viewBox',b.dataset.vb);}});
  layout();
}}
function select(p){{
  var d=+p.dataset.day,ns=p.dataset.n.split(',').map(Number),day=T[d];
  info.innerHTML='<p class="a-section__note"><span class="dot" style="background:'+day.color+'"></span>'+esc(day.name)+'</p><ol class="route-stops" aria-label="Selected stops"></ol>';
  var selected=info.querySelector('.route-stops');
  document.querySelectorAll('.route-stop.hl').forEach(function(x){{x.classList.remove('hl');}});
  day.stops.filter(function(s){{return ns.indexOf(s.n)>-1;}}).forEach(function(v){{
    var card=document.getElementById('leg-'+d+'-'+v.n),copy=card.cloneNode(true);
    copy.removeAttribute('id');
    if(!v.how){{var travel=copy.querySelector('.travel-actions');if(travel)travel.remove();}}
    selected.appendChild(copy);
    card.classList.add('hl');
  }});
  svg.querySelectorAll('.pin.sel').forEach(function(x){{x.classList.remove('sel');}});p.classList.add('sel');
  if(cur==='all')show(String(d));
}}
btns.forEach(function(b){{b.addEventListener('click',function(){{show(b.dataset.day);}});}});
svg.querySelectorAll('.pin').forEach(function(p){{p.addEventListener('click',function(){{select(p);}});p.addEventListener('keydown',function(e){{if(e.key==='Enter'||e.key===' '){{e.preventDefault();select(p);}}}});}});

var drag=null,pts={{}},moved=false;
function vb(){{var v=svg.viewBox.baseVal;return [v.x,v.y,v.width,v.height];}}
function scale(){{return svg.viewBox.baseVal.width/(svg.getBoundingClientRect().width||800);}}
function zoomAt(f,px,py){{var v=vb(),r=svg.getBoundingClientRect();var fx=px==null?0.5:(px-r.left)/r.width,fy=py==null?0.5:(py-r.top)/r.height;var w=Math.min(Math.max(v[2]*f,40),1100),h=w*v[3]/v[2];svg.setAttribute('viewBox',[v[0]+(v[2]-w)*fx,v[1]+(v[3]-h)*fy,w,h].join(' '));layout();}}
document.getElementById('zin').addEventListener('click',function(){{zoomAt(0.6);}});
document.getElementById('zout').addEventListener('click',function(){{zoomAt(1/0.6);}});
document.getElementById('zreset').addEventListener('click',function(){{show(cur);}});
svg.addEventListener('wheel',function(e){{if(!e.ctrlKey&&!e.metaKey&&!e.altKey)return;e.preventDefault();zoomAt(e.deltaY<0?0.85:1/0.85,e.clientX,e.clientY);}},{{passive:false}});
svg.addEventListener('dblclick',function(e){{e.preventDefault();zoomAt(0.6,e.clientX,e.clientY);}});
svg.addEventListener('pointerdown',function(e){{pts[e.pointerId]=[e.clientX,e.clientY];moved=false;drag={{v:vb(),x:e.clientX,y:e.clientY,s:scale(),d:null}};var k=Object.keys(pts);if(k.length===2){{var a=pts[k[0]],b=pts[k[1]];drag.d=Math.hypot(a[0]-b[0],a[1]-b[1]);drag.c=[(a[0]+b[0])/2,(a[1]+b[1])/2];}}}});
window.addEventListener('pointermove',function(e){{if(!drag||!pts[e.pointerId])return;pts[e.pointerId]=[e.clientX,e.clientY];var k=Object.keys(pts);
  if(k.length===2&&drag.d){{var a=pts[k[0]],b=pts[k[1]],d=Math.hypot(a[0]-b[0],a[1]-b[1]);svg.setAttribute('viewBox',drag.v.join(' '));zoomAt(drag.d/d,drag.c[0],drag.c[1]);moved=true;return;}}
  var dx=e.clientX-drag.x,dy=e.clientY-drag.y;if(Math.abs(dx)+Math.abs(dy)>4)moved=true;if(!moved)return;
  svg.setAttribute('viewBox',[drag.v[0]-dx*drag.s,drag.v[1]-dy*drag.s,drag.v[2],drag.v[3]].join(' '));}});
function up(e){{delete pts[e.pointerId];if(!Object.keys(pts).length){{if(drag&&moved)layout();drag=null;}}else if(drag){{drag.v=vb();drag.d=null;var k=Object.keys(pts);drag.x=pts[k[0]][0];drag.y=pts[k[0]][1];}}}}
window.addEventListener('pointerup',up);window.addEventListener('pointercancel',up);
svg.addEventListener('click',function(e){{if(moved){{e.stopPropagation();e.preventDefault();}}}},true);
window.addEventListener('resize',layout);
show('0');
}})();
</script>
<style>
.daybar{{display:flex;flex-wrap:wrap;gap:8px;margin:8px 0}}
.daybtn{{font:inherit;padding:6px 12px;border-radius:999px;border:1px solid #94a3b8;background:transparent;color:inherit;cursor:pointer;min-height:36px}}
.daybtn[aria-pressed="true"]{{border-color:currentColor;font-weight:700;box-shadow:inset 0 0 0 1px currentColor}}
.dot{{display:inline-block;width:10px;height:10px;border-radius:50%;margin-right:6px;vertical-align:middle}}
.mapfig{{padding:0;overflow:hidden;margin:0;position:relative}}
#tripmap{{touch-action:none;cursor:grab;user-select:none;-webkit-user-select:none}}
.zoomctl{{position:absolute;top:8px;right:8px;display:flex;flex-direction:column;gap:4px;z-index:1}}
.zoomctl button{{width:36px;height:36px;border-radius:8px;border:1px solid #94a3b8;background:#fff;color:#0f172a;font-size:18px;line-height:1;cursor:pointer}}
@media (max-width:500px){{.zoomctl{{position:static;flex-direction:row;justify-content:flex-end;padding:8px}}}}
#tripmap{{width:100%;height:auto;aspect-ratio:6/5;display:block}}
.pin:focus{{outline:none}} .pin:focus circle,.pin.sel circle{{stroke:#0f172a;stroke-width:3}}
.tiles{{filter:saturate(.75)}} .tiles image{{pointer-events:none}} .has-tiles .nb,.has-tiles .big{{display:none}} .mapattr{{font-size:10px;opacity:.6;padding:2px 8px 4px;text-align:right}}
@media (prefers-color-scheme:dark){{.tiles{{filter:invert(1) hue-rotate(180deg) brightness(.85)}}}}
.route-stops{{--place-line:rgb(var(--border-secondary));--place-card:rgb(var(--bg-elevated));--place-alt:rgb(var(--bg-wash));--place-muted:rgb(var(--text-secondary));display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;list-style:none;margin:0;padding:0}}
@media (max-width:640px){{.route-stops{{grid-template-columns:1fr}}}}
.route-stop{{border:1px solid var(--place-line);border-radius:14px;background:var(--place-card);padding:14px;min-width:0}}
.route-stop.hl{{box-shadow:inset 0 0 0 2px #ca8a04}}
.route-meta{{color:var(--place-muted);font-size:12px;font-weight:700}}
.route-name{{margin:3px 0;font-size:18px;line-height:1.25}}
.route-note,.route-tips{{font-size:14px;margin:6px 0 0}}
.route-tips{{padding-left:18px}}
.stopinfo{{margin-top:12px}}
.stopinfo .route-stops{{grid-template-columns:1fr;margin-top:8px}}
</style><style>'''+open('map-links.css').read()+'</style>'
open('map-body.html','w').write(body)
print('ok',len(body),VB)
