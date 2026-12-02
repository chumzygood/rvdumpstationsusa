"""Dec 2 2026: local-government RV dump stations in Texas from official government pages, captured by direct HTTPS
request on 2026-12-02 and frozen as text in research/<id>-2026-12-02.txt (+ sha256):
- Travis County Parks: Arkansas Bend Park and Pace Bend Park list "RV dump station(s)" in each park's own
  "Activities and Amenities" list; addresses are each park page's published address.
- City of Greenville Wastewater Treatment Plant: "Free RV dump station available to the public, weekdays from 8:00 AM to
  4:00 PM". The City page publishes no street address (only "Greenville, TX 75403"), so no street is stored.
Love's, TA/Petro, Pilot Flying J, TPWD, Recreation.gov and KOA Texas candidates were re-checked the same day and gave
no new qualifying property (see research/coverage-notes.md). Unknowns stay unknown."""
from pathlib import Path
import json,hashlib,re
ROOT=Path(__file__).resolve().parents[1]; D='2026-12-02'
UNK=None
out=[]
def src(url,p,ev,typ='local_government'):
  sha=hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
  return {'url':url,'snapshot':p,'sha256':sha,'capture_method':f'Direct HTTPS request to the public official page on {D}; visible text frozen.','type':typ,'supports':['dump_station','location'],'evidence':ev}
for sid,slug,pname,street,city,zip_,marker in [
  ('travis-arkansas-bend','arkansas-bend','Arkansas Bend Park (Travis County Parks)','16900 Cherry Lane','Lago Vista','78645','RV dump stations'),
  ('travis-pace-bend','pace-bend','Pace Bend Park (Travis County Parks)','2805 Pace Bend Road North','Spicewood','78669','RV dump station')]:
  url=f'https://parks.traviscountytx.gov/parks/{slug}'
  p=f'research/travis-{slug}-{D}.txt'; t=(ROOT/p).read_text()
  am=re.search(r'Activities and Amenities (.*?) Know Before You Go',t); assert am and marker in am.group(1),sid
  assert f'Address {street} {city}, TX {zip_}' in t,sid
  rec={'id':sid,'property_name':pname,'name':pname+' — RV dump station','operator':'Travis County Parks','source_type':'local_government','state':'Texas','state_code':'TX','city':city,
       'address':{'street':street,'city':city,'region':'TX','postal_code':zip_,'country':'US','precision':'Park address published by Travis County Parks; verify the dump-station location inside the park.'},'last_checked':D,
       'verification_scope':'Official county park page lists the dump-station amenity. Not an on-site inspection or confirmation that it is open today. One record per park, not per lane or physical outlet.',
       'park_status':'Operating status not confirmed; check operator','alerts':[],'source_url':url,'operator_url':url,
       'sources':[src(url,p,f'Park “Activities and Amenities” list includes “{marker}”. Park day-use and camping hours are not assumed to be dump-station hours.')],
       'question_overrides':{}}
  if slug=='pace-bend':
    rec['alerts'].append({'text':'Travis County Parks: primitive camping is limited while most West cove campsites are closed for construction (park page, checked 2026-12-02).','url':url})
  out.append(rec)
# City of Greenville WWTP
url='https://greenvilletx.gov/77/Wastewater-Treatment-Plant'; p=f'research/greenville-wwtp-{D}.txt'; t=(ROOT/p).read_text()
s='Free RV dump station available to the public, weekdays from 8:00 AM to 4:00 PM'; assert s in t
assert 'Wastewater Treatment Plant Physical Address Greenville , TX 75403 Phone: (903) 457-3100' in t
rec={'id':'greenville-wwtp','property_name':'City of Greenville Wastewater Treatment Plant','name':'City of Greenville Wastewater Treatment Plant — RV dump station','operator':'City of Greenville','source_type':'local_government','state':'Texas','state_code':'TX','city':'Greenville',
     'address':{'street':None,'city':'Greenville','region':'TX','postal_code':'75403','country':'US','precision':'The City page publishes no street address for the plant (only Greenville, TX 75403); call (903) 457-3100 for directions.'},'last_checked':D,
     'verification_scope':'Official City of Greenville page states the public RV dump station. Not an on-site inspection or confirmation that it is open today.',
     'park_status':'Operating status not confirmed; check operator','alerts':[],'source_url':url,'operator_url':url,
     'sources':[src(url,p,f'“{s}” (City of Greenville Wastewater Treatment Plant page, Additional Services).')],
     'question_overrides':{
       'fee':{'status':'documented','answer':'Free (City of Greenville: “Free RV dump station available to the public”).','source_url':url},
       'non_guest_access':{'status':'documented','answer':'Yes — the City says the free RV dump station is available to the public.','source_url':url},
       'hours':{'status':'documented','answer':'Weekdays 8:00 AM to 4:00 PM (City of Greenville Wastewater Treatment Plant page).','source_url':url}}}
out.append(rec)
(ROOT/f'research/additional-stations-{D}.json').write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
print('records',len(out))
