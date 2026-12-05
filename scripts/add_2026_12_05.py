"""Dec 5 2026: Texas public-agency RV dump stations from official pages, captured by direct HTTPS request on 2026-12-05
and frozen as text in research/<id>-2026-12-05.txt (+ sha256):
- Coleto Creek Park and Reservoir (Guadalupe-Blanco River Authority, a Texas public agency; stored as local_government):
  the park page's Camping amenities list includes "Dump Station"; physical address from the same page.
- City of Borger RV Park in Huber Park (City of Borger Public Works): "The spaces do not have sewer hook-ups, but the park
  does have a dump station." The page gives only "South Main St within Huber Park" (no street number).
Not added: City of Lamesa RV Parking Area (the City page lists "Water and sewer dump stations" but gives no park name or
address); Levelland RV park document (server error). Unknowns stay unknown; campground stay fees are not assumed to be dump fees."""
from pathlib import Path
import json,hashlib,re
ROOT=Path(__file__).resolve().parents[1]; D='2026-12-05'
out=[]
def src(url,p,ev,supports):
  sha=hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
  return {'url':url,'snapshot':p,'sha256':sha,'capture_method':f'Direct HTTPS request to the public official page on {D}; visible text frozen.','type':'local_government','supports':supports,'evidence':ev}
sp=lambda t: re.sub(r'\s+',' ',t)
# GBRA Coleto Creek Park
u='https://www.gbra.org/recreation/coleto-creek-park/'; p=f'research/gbra-coleto-creek-park-{D}.txt'; t=sp((ROOT/p).read_text())
s='Fifty-nine campsites with full hookups (20/30/50 amp electrical service, water, sewage, BBQ grill and picnic table) Dump Station Laundry Facilities'; assert s in t
assert 'Physical Address: 365 Coleto Park Road, Victoria, Texas 77905' in t
assert 'GATE HOURS Park Gates Locked from Midnight to 6:00 a.m.' in t
out.append({'id':'gbra-coleto-creek-park','property_name':'Coleto Creek Park and Reservoir (GBRA)','name':'Coleto Creek Park and Reservoir (GBRA) — RV dump station','operator':'Guadalupe-Blanco River Authority (GBRA)','source_type':'local_government','state':'Texas','state_code':'TX','city':'Victoria',
  'address':{'street':'365 Coleto Park Road','city':'Victoria','region':'TX','postal_code':'77905','country':'US','precision':'Park physical address published on the GBRA page; verify the dump-station location inside the park.'},'last_checked':D,
  'verification_scope':'Official GBRA park page lists a dump station among camping amenities. Not an on-site inspection or confirmation that it is open today.',
  'park_status':'Operating status not confirmed; check operator','alerts':[],'source_url':u,'operator_url':u,
  'sources':[src(u,p,'GBRA Coleto Creek Park page, Camping amenities: “Dump Station” (listed after the full-hookup campsites). Park office and gate hours (“Park Gates Locked from Midnight to 6:00 a.m.”) are not assumed to be dump-station hours; no dump fee or non-guest rule is published.',['dump_station','location'])],
  'question_overrides':{}})
# City of Borger RV Park (Huber Park)
u='https://borgertx.gov/376/RV-Park'; p=f'research/borger-huber-park-rv-park-{D}.txt'; t=sp((ROOT/p).read_text())
s='The City of Borger Rv Park is an 8-space facility located at South Main St within Huber Park. Each space has water and electrical hookups. The spaces do not have sewer hook-ups, but the park does have a dump station.'; assert s in t
assert 'City Hall 600 N Main Street PO Box 5250 Borger, TX 79008-5250' in t
out.append({'id':'borger-huber-park-rv-park','property_name':'City of Borger RV Park (Huber Park)','name':'City of Borger RV Park (Huber Park) — RV dump station','operator':'City of Borger Public Works','source_type':'local_government','state':'Texas','state_code':'TX','city':'Borger',
  'address':{'street':None,'city':'Borger','region':'TX','postal_code':None,'country':'US','precision':'The City page says only that the RV park is “located at South Main St within Huber Park” (no street number or ZIP); call Public Works at 806-273-0956 for directions.'},'last_checked':D,
  'verification_scope':'Official City of Borger page says the RV park has a dump station. Not an on-site inspection or confirmation that it is open today.',
  'park_status':'Operating status not confirmed; check operator','alerts':[],'source_url':u,'operator_url':u,
  'sources':[src(u,p,f'City of Borger RV Park page: “{s}” Campground stays are free (72-hour limit), but no dump-only fee, hours or non-camper rule is published.',['dump_station','location'])],
  'question_overrides':{}})
(ROOT/f'research/additional-stations-{D}.json').write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
print('records',len(out))
