"""Dec 14 2026: one Texas RV dump station from the official USACE Fort Worth District Wright Patman Lake Corps Parks page, frozen in
research/usace-wrightpatman-corpsparks-2026-12-14.txt (+ sha256), captured by direct HTTPS request on 2026-12-14:
- Oak Park — Wright Patman Lake: "Oak Park is a day use facility open from April 1 - Oct 31." … "A dump station is located within the park."
  Clear Springs, Piney Point, Rocky Point and Malden Lake campgrounds on the same page are already listed.
Not added: Joe Pool, Grapevine and Lavon Corps-park pages (no dump mention beyond East Fork, already listed); City of Fredericksburg Lady Bird Johnson
RV Park, City of Llano, Ballinger and Lampasas pages, Brazos River Authority camping page (no dump station named).
Unknowns stay unknown: dump fee, potable water, non-guest access, hours of the dump itself, payment, big-rig access."""
from pathlib import Path
import json,hashlib,re
ROOT=Path(__file__).resolve().parents[1]; D='2026-12-14'
sha=lambda p: hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
sp=lambda t: re.sub(r'\s+',' ',t)
u='https://www.swf-wc.usace.army.mil/wrightpatman/Recreation/Parks/Corpsparks.shtml'; p=f'research/usace-wrightpatman-corpsparks-{D}.txt'; t=sp((ROOT/p).read_text())
s1='Oak Park is a day use facility open from April 1 - Oct 31.'; assert s1 in t
s2='Oak Park has 25 picnic sites with tables and upright grills which may be used on a first come - first served basis from 8:00 A.M. until 8:00 P.M. at no charge. Water and electricity are not supplied to these sites. A dump station is located within the park.'; assert s2 in t
s3='Fees: Day use pavilion $25. Open April 1 - October 31.'; assert s3 in t
M=f'Direct HTTPS request to the official USACE page on {D}; visible text frozen.'
out=[{'id':'usace-wrightpatman-oak-park','property_name':'Oak Park — Wright Patman Lake','name':'Oak Park — Wright Patman Lake — RV dump station','operator':'U.S. Army Corps of Engineers','source_type':'federal_usace','state':'Texas','state_code':'TX','city':'Wright Patman Lake area',
  'address':{'street':None,'city':'Wright Patman Lake area','region':'TX','postal_code':None,'country':'US','precision':'Street address not confirmed. This is a lake-area listing, not a municipal-city or precise-entrance claim; follow the official operator directions (Wright Patman Lake project office).'},
  'last_checked':D,'verification_scope':'Official USACE Wright Patman Lake Corps Parks page says a dump station is located within this day-use park (open April 1 - October 31). Not an on-site inspection or confirmation that it is open today. One record per property, not per lane or physical outlet.',
  'park_status':'Operating status not confirmed; check operator','alerts':[],'source_url':u,'operator_url':u,
  'sources':[{'url':u,'snapshot':p,'sha256':sha(p),'capture_method':M,'type':'federal_usace','supports':['dump_station','location','park_information'],
    'evidence':f'USACE Wright Patman Lake Corps Parks page, Oak Park: “{s1}” … “{s2}” “{s3}” (park season and day-use hours; dump-station hours and fee are not published).'}],
  'question_overrides':{'seasonal':{'status':'documented','answer':'USACE: “Oak Park is a day use facility open from April 1 - Oct 31.” (park season; a separate dump-station season is not stated).','source_url':u}}}]
(ROOT/f'research/additional-stations-{D}.json').write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
print('records',len(out))
