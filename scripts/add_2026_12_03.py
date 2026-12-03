"""Dec 3 2026: Nueces County coastal parks (local government) whose official County pages state an RV dump station.
The County's web server returns 403 to direct HTTPS requests from the build box, so the public pages were read via web
fetch on 2026-12-03 and their visible text frozen in research/nueces-*-2026-12-03.txt (+ sha256):
- I.B. Magee Beach Park (Port Aransas): County facility directory lists "RV Dump Station - Dump and City water tank fill is
  included to campers and non-registered guests." Address is the directory's published address.
- Padre Balli Park (Corpus Christi): County coastal-parks rates page lists "Dump and Water Fill (non-registered campers) $10";
  the 30-amp campsite rate includes dump. Address from the County facility directory.
River Ranch County Park (Williamson County) was checked: its own page does not state a dump station and the facilities-map
PDF is blocked (403), so it is not added. Falcon County Park (Starr County) has no official page stating a dump station.
Unknowns stay unknown."""
from pathlib import Path
import json,hashlib
ROOT=Path(__file__).resolve().parents[1]; D='2026-12-03'
out=[]
def src(url,p,ev,supports):
  sha=hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
  return {'url':url,'snapshot':p,'sha256':sha,'capture_method':f'Web fetch of the public official page on {D} (direct HTTPS request returned 403); visible text frozen.','type':'local_government','supports':supports,'evidence':ev}
# I.B. Magee Beach Park
u='https://www.nuecesco.com/Home/Components/FacilityDirectory/FacilityDirectory/284/'; p=f'research/nueces-ib-magee-{D}.txt'; t=(ROOT/p).read_text()
s='RV Dump Station - Dump and City water tank fill is included to campers and non-registered guests.'; assert s in t
assert 'Address: 321 North on the Beach Port Aransas, TX 78373' in t
out.append({'id':'nueces-ib-magee-beach-park','property_name':'I.B. Magee Beach Park (Nueces County)','name':'I.B. Magee Beach Park (Nueces County) — RV dump station','operator':'Nueces County Coastal Parks','source_type':'local_government','state':'Texas','state_code':'TX','city':'Port Aransas',
  'address':{'street':'321 North on the Beach','city':'Port Aransas','region':'TX','postal_code':'78373','country':'US','precision':'Park address published in the Nueces County facility directory; verify the dump-station location inside the park.'},'last_checked':D,
  'verification_scope':'Official Nueces County page lists the RV dump station. Not an on-site inspection or confirmation that it is open today.',
  'park_status':'Operating status not confirmed; check operator','alerts':[],'source_url':u,'operator_url':u,
  'sources':[src(u,p,f'Nueces County facility directory, Amenities: “{s}”',['dump_station','location','non_guest_access'])],
  'question_overrides':{'non_guest_access':{'status':'documented','answer':'Yes — Nueces County says dump and City water tank fill are available to campers and non-registered guests.','source_url':u}}})
# Padre Balli Park
u1='https://www.nuecesbeachparks.com/padre-balli-park'; p1=f'research/nueces-padre-balli-rates-{D}.txt'; t1=(ROOT/p1).read_text()
u2='https://www.nuecesco.com/Home/Components/FacilityDirectory/FacilityDirectory/114/'; p2=f'research/nueces-padre-balli-directory-{D}.txt'; t2=(ROOT/p2).read_text()
f='Dump and Water Fill (non-registered campers) $10'; assert f in t1
assert '30 AMP Water and Electric Campsite includes: 30 AMP electricity water dump shower facility $25 Daily' in t1
assert 'Address: 15829 Park Rd 22 Corpus Christi, TX 78418' in t2
out.append({'id':'nueces-padre-balli-park','property_name':'Padre Balli Park (Nueces County)','name':'Padre Balli Park (Nueces County) — RV dump station','operator':'Nueces County Coastal Parks','source_type':'local_government','state':'Texas','state_code':'TX','city':'Corpus Christi',
  'address':{'street':'15829 Park Rd 22','city':'Corpus Christi','region':'TX','postal_code':'78418','country':'US','precision':'Park address published in the Nueces County facility directory; verify the dump-station location inside the park.'},'last_checked':D,
  'verification_scope':'Official Nueces County coastal-parks rates page lists dump and water fill for non-registered campers. Not an on-site inspection or confirmation that it is open today.',
  'park_status':'Operating status not confirmed; check operator','alerts':[],'source_url':u1,'operator_url':u1,
  'sources':[src(u1,p1,f'Nueces County coastal parks Padre Balli Park RATES: “{f}”; the 30 AMP Water and Electric Campsite “includes: 30 AMP electricity water dump shower facility”.',['dump_station','fee','non_guest_access']),
             src(u2,p2,'Nueces County facility directory: “Address: 15829 Park Rd 22 Corpus Christi, TX 78418” (location for the park whose rates page lists the dump).',['location'])],
  'question_overrides':{
    'fee':{'status':'documented','answer':'$10 for dump and water fill for non-registered campers; included with the 30-amp water and electric campsite (Nueces County rates).','source_url':u1},
    'non_guest_access':{'status':'documented','answer':'Yes — Nueces County lists “Dump and Water Fill (non-registered campers) $10”.','source_url':u1}}})
(ROOT/f'research/additional-stations-{D}.json').write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
print('records',len(out))
