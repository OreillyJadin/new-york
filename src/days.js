(function(){
var K='nyc-days-v1',DK='nyc-days-dirty-v1',st={},dirty={},ver={};
var SB_URL='https://lkylwxwvvtrvqnxgckjr.supabase.co';
var SB_KEY='sb_publishable_LwXj8U3gXfVLxM1_5Hfblg_PbXhAl8E';
var SB_REST=SB_URL+'/rest/v1/trip_completions';
var SB_WS='wss://lkylwxwvvtrvqnxgckjr.supabase.co/realtime/v1/websocket?apikey='+encodeURIComponent(SB_KEY)+'&vsn=1.0.0';
try{st=JSON.parse(localStorage.getItem(K)||'{}');}catch(e){}
try{dirty=JSON.parse(localStorage.getItem(DK)||'{}');}catch(e){}
function save(){try{localStorage.setItem(K,JSON.stringify(st));localStorage.setItem(DK,JSON.stringify(dirty));}catch(e){}}
var tabs=[].slice.call(document.querySelectorAll('.dtabs [role=tab]')),cur=-1;
function sel(i,focus){if(i<0||i>=tabs.length)return;tabs.forEach(function(t,j){var on=j===i;t.setAttribute('aria-selected',on);t.tabIndex=on?0:-1;document.getElementById(t.getAttribute('aria-controls')).hidden=!on;});if(focus)tabs[i].focus();try{tabs[i].scrollIntoView({block:'nearest',inline:'center'});}catch(e){}cur=i;}
tabs.forEach(function(t,i){t.addEventListener('click',function(){sel(i);});t.addEventListener('keydown',function(e){if(e.key==='ArrowRight'){sel(i+1,1);e.preventDefault();}if(e.key==='ArrowLeft'){sel(i-1,1);e.preventDefault();}});});
document.querySelectorAll('.pn').forEach(function(b){b.addEventListener('click',function(){sel(+b.dataset.go);window.scrollTo(0,0);});});
function paintChecks(){document.querySelectorAll('input[data-k]').forEach(function(c){c.checked=!!st[c.dataset.k];});}
function paintDone(p){p.querySelectorAll('.stop').forEach(function(li){var b=li.querySelector('.done'),on=!!st[b.dataset.k];b.setAttribute('aria-pressed',on);li.classList.toggle('is-done',on);p.querySelectorAll('.dpin[data-n="'+li.dataset.n+'"]').forEach(function(g){g.classList.toggle('is-done',on);});});}
function paintAll(){paintChecks();document.querySelectorAll('.dpanel').forEach(paintDone);}
function pushKey(k,val,seq){
 if(typeof fetch!=='function')return;
 fetch(SB_REST+'?on_conflict=item_key',{
  method:'POST',
  headers:{'apikey':SB_KEY,'Content-Type':'application/json','Prefer':'resolution=merge-duplicates,return=minimal'},
  body:JSON.stringify({item_key:k,completed:!!val,updated_at:new Date().toISOString()})
 }).then(function(r){
  if(!r.ok)return;
  if((ver[k]||0)===seq){delete dirty[k];save();}
 }).catch(function(){});
}
function flushDirty(){
 Object.keys(dirty).forEach(function(k){
  var seq=(ver[k]||0)+1;ver[k]=seq;
  pushKey(k,!!dirty[k],seq);
 });
}
function setKey(k,val){
 val=!!val;st[k]=val;dirty[k]=val;
 var seq=(ver[k]||0)+1;ver[k]=seq;
 save();paintAll();live();pushKey(k,val,seq);
}
function sameState(a,b){
 var ks=Object.keys(a),kb=Object.keys(b),i;
 for(i=0;i<ks.length;i++){if(!!a[ks[i]]!==!!b[ks[i]])return false;}
 for(i=0;i<kb.length;i++){if(!!a[kb[i]]!==!!b[kb[i]])return false;}
 return true;
}
var pulling=false;
function pull(){
 if(typeof fetch!=='function'||pulling)return;
 pulling=true;
 fetch(SB_REST+'?select=item_key,completed',{headers:{'apikey':SB_KEY},cache:'no-store'}).then(function(r){
  if(!r.ok)throw new Error('http '+r.status);
  return r.json();
 }).then(function(rows){
  var next={};
  if(Array.isArray(rows)){rows.forEach(function(row){if(row&&typeof row.item_key==='string')next[row.item_key]=!!row.completed;});}
  Object.keys(dirty).forEach(function(k){next[k]=!!dirty[k];});
  if(!sameState(st,next)){st=next;save();paintAll();live();}
 }).catch(function(){}).finally(function(){pulling=false;});
}
function connectRealtime(){
 if(typeof WebSocket!=='function')return;
 var ws=null,hb=null,ref=1,retry=2000;
 function send(msg){if(ws&&ws.readyState===1){try{ws.send(JSON.stringify(msg));}catch(e){}}}
 function open(){
  try{ws=new WebSocket(SB_WS);}catch(e){return;}
  ws.onopen=function(){
   retry=2000;
   send({topic:'realtime:public:trip_completions',event:'phx_join',payload:{config:{broadcast:{self:false},presence:{key:''},postgres_changes:[{event:'*',schema:'public',table:'trip_completions'}]}},ref:String(ref++)});
   clearInterval(hb);
   hb=setInterval(function(){send({topic:'phoenix',event:'heartbeat',payload:{},ref:String(ref++)});},25000);
  };
  ws.onmessage=function(ev){
   try{
    var m=JSON.parse(ev.data);
    if(m.event==='postgres_changes'&&m.payload){
     var rec=(m.payload.data&&m.payload.data.record)||m.payload.record;
     if(rec&&typeof rec.item_key==='string'&&!(rec.item_key in dirty)){
      var v=!!rec.completed;
      if(!!st[rec.item_key]!==v){st[rec.item_key]=v;save();paintAll();live();}
     }
    }
   }catch(e){}
  };
  ws.onclose=function(){
   clearInterval(hb);ws=null;
   setTimeout(open,retry);retry=Math.min(retry*2,30000);
  };
  ws.onerror=function(){try{ws.close();}catch(e){}};
 }
 open();
}
document.querySelectorAll('input[data-k]').forEach(function(c){c.checked=!!st[c.dataset.k];c.addEventListener('change',function(){setKey(c.dataset.k,c.checked);});});
document.querySelectorAll('.dpanel').forEach(function(p){
 p.querySelectorAll('.done').forEach(function(b){b.addEventListener('click',function(){setKey(b.dataset.k,!st[b.dataset.k]);});});
 paintDone(p);
 function go(n){var li=p.querySelector('.stop[data-n="'+n+'"]');if(!li)return;p.querySelectorAll('.stop.hl').forEach(function(x){x.classList.remove('hl');});li.classList.add('hl');li.scrollIntoView({behavior:'smooth',block:'center'});}
 p.querySelectorAll('.dpin').forEach(function(g){g.addEventListener('click',function(){go(g.dataset.n);});g.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();go(g.dataset.n);}});});
 var x0=null,y0=null;p.addEventListener('touchstart',function(e){if(e.target.closest('svg,a,button,input,label'))return;x0=e.touches[0].clientX;y0=e.touches[0].clientY;},{passive:true});
 p.addEventListener('touchend',function(e){if(x0==null)return;var dx=e.changedTouches[0].clientX-x0,dy=e.changedTouches[0].clientY-y0;x0=null;if(Math.abs(dx)>70&&Math.abs(dx)>2*Math.abs(dy)){sel(cur+(dx<0?1:-1));}},{passive:true});
});
function nyNow(){var q=(location.search.match(/[?&]now=([^&]+)/)||[])[1];if(q){q=decodeURIComponent(q);return {d:q.slice(0,10),m:+q.slice(11,13)*60+ +q.slice(14,16)};}
 try{var f={};new Intl.DateTimeFormat('en-CA',{timeZone:'America/New_York',year:'numeric',month:'2-digit',day:'2-digit',hour:'2-digit',minute:'2-digit',hourCycle:'h23'}).formatToParts(new Date()).forEach(function(x){f[x.type]=x.value;});return {d:f.year+'-'+f.month+'-'+f.day,m:+f.hour*60+ +f.minute};}catch(e){return null;}}
var days=[].slice.call(document.querySelectorAll('.dpanel[data-date]'));
function esc(s){var d=document.createElement('div');d.textContent=s;return d.innerHTML;}
function live(){var n=nyNow(),tm=document.getElementById('tripmode');days.forEach(function(p){p.querySelector('.live').hidden=true;p.querySelectorAll('.is-now').forEach(function(x){x.classList.remove('is-now');});});
 if(!n)return -1;var di=-1,m=n.m;days.forEach(function(p,i){if(p.dataset.date===n.d)di=i;});
 if(di>0&&m<240){di-=1;m+=1440;}
 if(di<0){tm.textContent=n.d<'2026-12-31'?'Trip mode turns on Dec 31: this page will open on that day and show what\u2019s next.':'';return -1;}
 tm.textContent='';var p=days[di],stops=[].slice.call(p.querySelectorAll('.stop')),now=null,next=null;
 stops.forEach(function(li){if(li.dataset.min!==''&&+li.dataset.min<=m)now=li;});
 for(var i=stops.indexOf(now)+1;i<stops.length;i++){var li=stops[i];if(!st[li.querySelector('.done').dataset.k]){next=li;break;}}
 var box=p.querySelector('.live'),h='<div class="lrow">';
 if(now){now.classList.add('is-now');p.querySelectorAll('.dpin[data-n="'+now.dataset.n+'"]').forEach(function(g){g.classList.add('is-now');});h+='<div><div class="lk">Now</div><div class="lv">'+esc(now.dataset.time)+' · '+esc(now.dataset.name)+'</div></div>';}
 if(next){h+='<div class="next"><div class="lk">Up next</div><div class="lv">'+(next.dataset.time?esc(next.dataset.time)+' · ':'')+esc(next.dataset.name)+'</div></div>';}
 else h+='<div><div class="lk">Up next</div><div class="lv">That\u2019s the day. Sweet dreams.</div></div>';
 h+='</div><button type="button" class="jump">Jump to now</button>';box.innerHTML=h;box.hidden=false;
 if(next){var target=box.querySelector('.next');next.querySelectorAll(':scope > .place-actions, :scope > .travel-actions').forEach(function(group){target.appendChild(group.cloneNode(true));});}
 box.querySelector('.jump').addEventListener('click',function(){var t=p.querySelector('.stop.is-now')||next;if(t)t.scrollIntoView({behavior:'smooth',block:'center'});});
 return di;}
var di=live();sel(di>=0?di+1:1);setInterval(live,60000);
flushDirty();pull();connectRealtime();
setInterval(function(){if(!document.hidden){flushDirty();pull();}},5000);
document.addEventListener('visibilitychange',function(){if(!document.hidden){flushDirty();pull();}});
window.addEventListener('focus',function(){flushDirty();pull();});
window.addEventListener('online',function(){flushDirty();pull();});
})();
