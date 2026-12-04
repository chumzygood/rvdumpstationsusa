"""Dec 4 2026: Texas public-agency RV dump stations from official pages, captured by direct HTTPS request on 2026-12-04
and frozen as text in research/<id>-2026-12-04.txt (+ sha256):
- Lake Bastrop South Shore Park (Lower Colorado River Authority, a Texas public agency; stored as local_government):
  the park page's "Available on-site" list includes "RV Dump Station"; address from the same page's Contact block.
- Dripping Springs Ranch Park (City of Dripping Springs): RV Reservations page, "$45 / Night Electric, Water, and Dump
  station included Reservations are mandatory"; address is the page's published physical address.
All other LCRA Parks pages in the site navigation were checked the same day; none list a dump station. Unknowns stay unknown."""
from pathlib import Path
import json,hashlib
ROOT=Path(__file__).resolve().parents[1]; D='2026-12-04'
out=[]
def src(url,p,ev,supports):
  sha=hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
  return {'url':url,'snapshot':p,'sha256':sha,'capture_method':f'Direct HTTPS request to the public official page on {D}; visible text frozen.','type':'local_government','supports':supports,'evidence':ev}
# LCRA Lake Bastrop South Shore Park
u='https://lcraparks.com/parks/lake-bastrop-south-shore-park'; p=f'research/lcra-lake-bastrop-south-shore-{D}.txt'; t=(ROOT/p).read_text()
assert 'Available on-site Boat Ramp Trails Pet Friendly Picnic Tables and Grills Restrooms (flushing) RV Dump Station Showers' in t
assert 'Address: 375 South Shore Rd., Bastrop, TX 78602 Phone: 512-498-1922' in t
assert 'Entrance Fees Adults – $5 Children (12 and younger) – Free Seniors (65 and older), Military and Disabled – $2' in t
out.append({'id':'lcra-lake-bastrop-south-shore','property_name':'Lake Bastrop South Shore Park (LCRA)','name':'Lake Bastrop South Shore Park (LCRA) — RV dump station','operator':'Lower Colorado River Authority (LCRA Parks)','source_type':'local_government','state':'Texas','state_code':'TX','city':'Bastrop',
  'address':{'street':'375 South Shore Rd.','city':'Bastrop','region':'TX','postal_code':'78602','country':'US','precision':'Park address published on the LCRA Parks page; verify the dump-station location inside the park.'},'last_checked':D,
  'verification_scope':'Official LCRA Parks page lists an RV dump station on site. Not an on-site inspection or confirmation that it is open today.',
  'park_status':'Operating status not confirmed; check operator','alerts':[],'source_url':u,'operator_url':u,
  'sources':[src(u,p,'LCRA Parks Lake Bastrop South Shore Park, “Available on-site” list includes “RV Dump Station”. Park entrance fees (adults $5) and park hours (“Park open daily (sunrise to sunset)”) are not assumed to be dump-station fees or hours.',['dump_station','location'])],
  'question_overrides':{}})
# City of Dripping Springs — Dripping Springs Ranch Park
u='https://www.drippingspringstx.gov/258/RV-Reservations'; p=f'research/dripping-springs-ranch-park-{D}.txt'; t=(ROOT/p).read_text()
s='RV Reservations $45 / Night Electric, Water, and Dump station included Reservations are mandatory'; assert s in t
assert 'Physical Address: 1042 Event Center Dr. - P.O. Box 384 Dripping Springs, Texas 78620' in t
out.append({'id':'dripping-springs-ranch-park','property_name':'Dripping Springs Ranch Park (City of Dripping Springs)','name':'Dripping Springs Ranch Park (City of Dripping Springs) — RV dump station','operator':'City of Dripping Springs','source_type':'local_government','state':'Texas','state_code':'TX','city':'Dripping Springs',
  'address':{'street':'1042 Event Center Dr.','city':'Dripping Springs','region':'TX','postal_code':'78620','country':'US','precision':'Ranch park physical address published on the City page; verify the dump-station location on site.'},'last_checked':D,
  'verification_scope':'Official City of Dripping Springs page lists a dump station included with RV reservations. Not an on-site inspection or confirmation that it is open today.',
  'park_status':'Operating status not confirmed; check operator','alerts':[],'source_url':u,'operator_url':u,
  'sources':[src(u,p,f'City of Dripping Springs, Dripping Springs Ranch Park RV Reservations: “{s}”.',['dump_station','location','fee'])],
  'question_overrides':{
    'fee':{'status':'documented','answer':'Included with an RV reservation ($45 per night with electric and water; reservations mandatory). No separate dump-only price is published.','source_url':u}}})
(ROOT/f'research/additional-stations-{D}.json').write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
print('records',len(out))
