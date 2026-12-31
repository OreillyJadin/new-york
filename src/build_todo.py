import json, html
B={b['id']:b for b in json.load(open('bookings.json'))}
E=html.escape
def g(i,k): return (B[i].get(k) or '') if i in B else ''
# (phase, when, id, title, target, action, link, link_label, status, note)
T=[
('later', 'Week of Dec 21', '13a-nyc-ferry-st-george', 'Check the NYC Ferry Jan 1 schedule', 'Fri Jan 1', "Look up the New Year's Day holiday schedule for the St. George route. No reservation needed; buy tickets in the NYC Ferry app.", 'https://www.ferry.nyc/routes-and-schedules/st-george/', 'NYC Ferry St. George', 'check', ''),
]
DONE=[
 ('Stella 34 Trattoria', "Thu Dec 31 · 1:30pm, in Macy's"),
 ('Rockettes at Radio City', 'Fri Jan 1 · 7:00pm'),
 ('Rockefeller Rink', 'Sat Jan 2 · 9:00am'),
 ('9/11 Memorial & Museum', 'Sat Jan 2 · 11:00am'),
 ('GOF 🥞🥞', 'Sat Jan 2 · 1:30pm reservation'),
 ('SUMMIT One Vanderbilt', 'Sat Jan 2 · 4:00pm for sunset'),
 ('Fraunces Tavern', 'Sun Jan 3 · 7:00pm'),
]
HOTELS=[
 ('Hilton Garden Inn Times Square South', 'Dec 31 to Jan 3'),
 ('Hampton Inn Brooklyn Downtown', 'Jan 3 to Jan 4'),
]
NONE=["St. Patrick's Cathedral Mass", "Juliana's Pizza", 'Staten Island Ferry (free)']
CH={'confirmed':('chip ok','Confirmed'),'available':('chip ok','Table seen Oct 16'),'check':('chip warn','Needs a check'),'unconfirmed':('chip warn','Release time unconfirmed'),'onsale':('chip ok','On sale')}
def item(t):
    ph,when,i,title,target,action,link,ll,st,note=t
    cls,lab=CH[st]; key='b10' if i=='13a-nyc-ferry-st-george' else i
    price=g(i,'price'); canc=g(i,'cancellation')
    extra=''.join(f'<p><strong>{k}:</strong> {E(v)}</p>' for k,v in [('Price',price),('Cancellation',canc)] if v and ph=='now' or (v and k=='Price' and ph=='later' and i not in ('2-bond-45-nye','11-losers-roll','13a-nyc-ferry-st-george')))
    srcs=' · '.join(f'<a href="{E(u)}" target="_blank" rel="noopener">source {j+1}</a>' for j,u in enumerate(B.get(i,{}).get('sources',[])[:4]))
    return f'''<li class="todo"><label class="tl"><input type="checkbox" data-key="{key}"> <span><strong>{E(title)}</strong> <span class="{cls}">{lab}</span><br><span class="a-section__note">{E(when)} → for {E(target)}</span></span></label>
<p>{E(action)}</p><p><a class="btn2" href="{E(link)}" target="_blank" rel="noopener">{E(ll)}</a></p>{f'<p class="a-section__note">{E(note)}</p>' if note else ''}
<details class="a-disclosure"><summary>Price, cancellation and sources</summary>{extra or '<p>No published price or policy found.</p>'}<p class="a-section__note">{srcs}</p></details></li>'''
checks=''.join(item(t) for t in T)
body=f'''<section class="a-section"><p class="a-prose">Booked stops, hotel dates and the remaining ferry schedule check. Checkmarks sync live across devices.</p>
<p><a class="btn2" href="booking-alarms.ics">Add trip reminders to my calendar</a> <span class="a-section__note">Delete older "NYC trip" alarms before importing to remove outdated booking reminders.</span></p>
<p class="a-section__note" id="progress" aria-live="polite"></p></section><hr>
<section class="a-section"><h2 class="a-section__title">Schedule checks</h2><ol class="todos">{checks}</ol></section><hr>
<section class="a-section"><h2 class="a-section__title">Already booked</h2><ul>{''.join(f'<li><strong>{E(a)}</strong>: {E(b)}</li>' for a,b in DONE)}</ul>
<h2 class="a-section__title">Hotel stays</h2><ul>{''.join(f'<li><strong>{E(a)}</strong>: {E(b)}</li>' for a,b in HOTELS)}</ul>
<h2 class="a-section__title">No booking needed</h2><ul>{''.join(f'<li>{E(x)}</li>' for x in NONE)}</ul></section>
<script>
(function(){{
var K='nyc-trip-todo-v1',s={{}},dirty={{}},ver={{}};
var MAP={{b10:'b:13a-nyc-ferry-st-george:later'}};
var SB_REST='https://lkylwxwvvtrvqnxgckjr.supabase.co/rest/v1/trip_completions';
var SB_KEY='sb_publishable_LwXj8U3gXfVLxM1_5Hfblg_PbXhAl8E';
try{{s=JSON.parse(localStorage.getItem(K)||'{{}}');}}catch(e){{}}
var boxes=document.querySelectorAll('input[data-key]');
function itemKey(k){{return MAP[k]||('bookings:'+k);}}
function upd(){{var d=0;boxes.forEach(function(b){{if(b.checked)d++;b.closest('li').classList.toggle('done',b.checked);}});document.getElementById('progress').textContent=d+' of '+boxes.length+' done';}}
function push(k,val,seq){{
 if(typeof fetch!=='function')return;
 fetch(SB_REST+'?on_conflict=item_key',{{
  method:'POST',
  headers:{{'apikey':SB_KEY,'Content-Type':'application/json','Prefer':'resolution=merge-duplicates,return=minimal'}},
  body:JSON.stringify({{item_key:itemKey(k),completed:!!val,updated_at:new Date().toISOString()}})
 }}).then(function(r){{if(r.ok&&(ver[k]||0)===seq)delete dirty[k];}}).catch(function(){{}});
}}
function pull(){{
 if(typeof fetch!=='function')return;
 fetch(SB_REST+'?select=item_key,completed',{{headers:{{'apikey':SB_KEY}},cache:'no-store'}}).then(function(r){{return r.ok?r.json():null;}}).then(function(rows){{
  if(!Array.isArray(rows))return;
  var byKey={{}};rows.forEach(function(row){{if(row&&typeof row.item_key==='string')byKey[row.item_key]=!!row.completed;}});
  boxes.forEach(function(b){{var k=b.dataset.key;if(k in dirty)return;var v=!!byKey[itemKey(k)];s[k]=v;b.checked=v;}});
  try{{localStorage.setItem(K,JSON.stringify(s));}}catch(e){{}}
  upd();
 }}).catch(function(){{}});
}}
boxes.forEach(function(b){{b.checked=!!s[b.dataset.key];b.addEventListener('change',function(){{var k=b.dataset.key,v=b.checked;s[k]=v;dirty[k]=v;var seq=(ver[k]||0)+1;ver[k]=seq;try{{localStorage.setItem(K,JSON.stringify(s));}}catch(e){{}}upd();push(k,v,seq);}});}});
upd();pull();
setInterval(function(){{if(!document.hidden)pull();}},5000);
document.addEventListener('visibilitychange',function(){{if(!document.hidden)pull();}});
window.addEventListener('focus',pull);
}})();
</script>
<script id="icsdata" type="text/plain">ICS_PLACEHOLDER</script>
<style>.todos{{padding-left:1.4em}}.todo{{margin:0 0 18px}}.chip{{display:inline-block;font-size:12px;font-weight:600;padding:2px 8px;border-radius:999px;margin-left:4px;white-space:nowrap}}.chip.ok{{background:#dcfce7;color:#166534}}.chip.warn{{background:#fef3c7;color:#92400e}}.btn2{{display:inline-block;padding:9px 14px;border-radius:8px;border:1px solid #1e3a8a;background:#1e40af;color:#fff!important;text-decoration:none;font-weight:600;font-size:15px;cursor:pointer}}.todo{{overflow-wrap:anywhere}}.tl{{display:flex;gap:10px;align-items:flex-start;cursor:pointer}}.tl input{{width:22px;height:22px;margin-top:2px;flex:none}}.todo.done>p,.todo.done>details{{opacity:.5}}.todo.done .tl strong{{text-decoration:line-through}}</style>'''
# ICS (UTC; ET = UTC-5 in Dec)
EV=[
 (7, '20261222T150000Z', 'Check NYC Ferry Jan 1 holiday schedule (St. George)', 'https://www.ferry.nyc/routes-and-schedules/st-george/'),
 (9, '20261228T150000Z', "Check St. Patrick's Cathedral Mass times for Jan 3", 'https://www.saintpatrickscathedral.org/'),
]
L=['BEGIN:VCALENDAR','VERSION:2.0','PRODID:-//NYC trip//EN','CALSCALE:GREGORIAN']
for j,dt,s,u in EV:
    L+=['BEGIN:VEVENT',f'UID:nyc-trip-{j}@devin',f'DTSTAMP:20261102T200000Z',f'DTSTART:{dt}',f'DURATION:PT20M',f'SUMMARY:{s}',f'URL:{u}',f'DESCRIPTION:{u}','BEGIN:VALARM','ACTION:DISPLAY',f'DESCRIPTION:{s}','TRIGGER:-PT30M','END:VALARM','BEGIN:VALARM','ACTION:DISPLAY',f'DESCRIPTION:{s}','TRIGGER:PT0M','END:VALARM','END:VEVENT']
L.append('END:VCALENDAR'); ics='\n'.join(L)
open('nyc-trip-booking-alarms.ics','w').write(ics.replace('\n','\r\n'))
open('todo-body.html','w').write(body.replace('ICS_PLACEHOLDER',ics))
print('ok',len(T))
