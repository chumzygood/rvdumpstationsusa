"""Dec 13 2026: one Texas public-agency property from the official Guadalupe-Blanco River Authority site (GBRA, a Texas public agency;
stored as local_government), captured by direct HTTPS request on 2026-12-13 and frozen as research/gbra-lake-wood-park-2026-12-13.txt (+ sha256):
- Lake Wood Park (167 County Road 254, Gonzales 78629): RV Camping amenities "Pull-Through 3 sites Water, 30-amp or 50-amp electrical hook-ups
  No sewer, dump station at park headquarters". The H-5 dam/Lake Wood itself is impaired (local news); the park page still lists camping, so the
  operating status stays "not confirmed".
Not added: GBRA Nolte Island Park and Canyon Lake Gorge (no dump mention); USACE Fort Worth District Corps-park pages for Proctor, Waco, Benbrook,
Aquilla and Cooper (no dump mention; other lake slugs return a generic page); TxDOT safety rest area pages (feature lists name no RV dump);
City of Littlefield Waylon Jennings RV Park (page names no dump station); Andrews Chamber of Commerce free RV parking (dump station stated, but a
chamber of commerce is not a government or travel-center operator source type). Unknowns stay unknown: dump fee, non-guest access, hours, potable water."""
from pathlib import Path
import json,hashlib,re
ROOT=Path(__file__).resolve().parents[1]; D='2026-12-13'
sp=lambda t: re.sub(r'\s+',' ',t)
def src(url,p,ev,supports):
  sha=hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
  return {'url':url,'snapshot':p,'sha256':sha,'capture_method':f'Direct HTTPS request to the public official page on {D}; visible text frozen.','type':'local_government','supports':supports,'evidence':ev}
u='https://www.gbra.org/recreation/lake-wood-park/'; p=f'research/gbra-lake-wood-park-{D}.txt'; t=sp((ROOT/p).read_text())
s='Pull-Through 3 sites Water, 30-amp or 50-amp electrical hook-ups No sewer, dump station at park headquarters'; assert s in t
a='Location 167 County Road 254 Gonzales, TX 78629-6268 Phone: 830-672-2779'; assert a in t
dr='Turn on FM 2091 South at the Lake Wood sign and head south for about 3 miles to the Park Headquarters Building.'; assert dr in t
fee='DAY USE FEE: $10.00 per vehicle per day, for all vehicles entering the park.'; assert fee in t
out=[{'id':'gbra-lake-wood-park','property_name':'Lake Wood Park (GBRA)','name':'Lake Wood Park (GBRA) — RV dump station','operator':'Guadalupe-Blanco River Authority (GBRA)','source_type':'local_government','state':'Texas','state_code':'TX','city':'Gonzales',
  'address':{'street':'167 County Road 254','city':'Gonzales','region':'TX','postal_code':'78629','country':'US','precision':'Park address published on the GBRA page; the dump station is at the park headquarters (about 3 miles south on FM 2091 from U.S. 90-A). Park phone 830-672-2779.'},'last_checked':D,
  'verification_scope':'Official GBRA Lake Wood Park page lists a dump station at park headquarters. Not an on-site inspection or confirmation that it is open today. One record per property.',
  'park_status':'Operating status not confirmed; check operator','alerts':[],'source_url':u,'operator_url':u,
  'sources':[src(u,p,f'GBRA Lake Wood Park page, RV Camping amenities: “{s}”. Directions: “{dr}” The page also says “{fee}” — a park entry fee, not a published dump-only fee; no dump hours or non-camper rule is published.',['dump_station','location'])],
  'question_overrides':{}}]
(ROOT/f'research/additional-stations-{D}.json').write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
print('records',len(out))
