import json, pathlib, re, unicodedata
from datetime import datetime, timezone, timedelta
root=pathlib.Path(__file__).resolve().parents[1]/'site'
p=root/'data/agenda.json'
data=json.loads(p.read_text())
out=root/'calendars';out.mkdir(exist_ok=True)
def esc(v): return str(v).replace('\\','\\\\').replace('\n','\\n').replace('\r','').replace(';','\\;').replace(',','\\,')
def fold(s):
    lines=[]; part=''
    for ch in s:
        if len((part+ch).encode())>75: lines.append(part);part=' '
        part+=ch
    return '\r\n'.join(lines+[part])
def dt(v): 
    x=datetime.fromisoformat(v.replace('Z','+00:00'))
    if x.tzinfo is None: raise ValueError('Fecha sin zona horaria')
    return x.astimezone(timezone.utc).strftime('%Y%m%dT%H%M%SZ')
def slug(s): return re.sub(r'[^a-z0-9]+','-',unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower()).strip('-')
def ics(name, matches):
    lines=['BEGIN:VCALENDAR','VERSION:2.0','PRODID:-//11 contra 11//Agenda//ES','CALSCALE:GREGORIAN','X-WR-CALNAME:'+esc(name)]
    for m in matches:
        assert re.fullmatch(r'[a-zA-Z0-9_-]{1,150}',m['id'])
        start=datetime.fromisoformat(m['start'].replace('Z','+00:00'))
        lines.extend(['BEGIN:VEVENT','UID:'+m['id']+'@11contra11','DTSTAMP:'+datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ'),'DTSTART:'+dt(m['start']),'DTEND:'+dt(m.get('end') or (start+timedelta(hours=2)).isoformat()),'SUMMARY:'+esc(m['home']+' vs '+m['away']),'DESCRIPTION:'+esc(m['competition']+' | '+m['source']),'SEQUENCE:'+str(int(m.get('sequence',0))),'END:VEVENT'])
    lines.append('END:VCALENDAR')
    return ('\r\n'.join(map(fold,lines))+'\r\n').encode()
matches=data['matches'];assert len({m['id'] for m in matches})==len(matches)
(out/'general.ics').write_bytes(ics('11 contra 11 — agenda', [m for m in matches if m.get('featured',True)]))
teams={t for m in matches for t in [m['home'],m['away']]}
old={x['name']:x['slug'] for x in data.get('calendars',[]) if re.fullmatch(r'[a-z0-9-]+',x['slug'])}
for t in sorted(teams):
    if t not in old:
        import hashlib
        old[t]=(slug(t) or 'equipo')+'-'+hashlib.sha256(t.encode()).hexdigest()[:8]
for name,sl in old.items(): (out/(sl+'.ics')).write_bytes(ics(name,[m for m in matches if name in [m['home'],m['away']]]))
data['calendars']=[{'name':n,'slug':s} for n,s in sorted(old.items())]
p.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
