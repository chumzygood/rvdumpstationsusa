"""Dec 18 2026: one Texas public-agency property from the official Trinity River Authority of Texas (TRA) Wolf Creek Park pages on Lake Livingston
(TRA is a Texas public agency; stored as local_government), captured by direct HTTPS request on 2026-12-18 and frozen as
research/tra-wolf-creek-{park-rules,campsite-map,reservations}-2026-12-18.txt (+ sha256):
- Wolf Creek Park (21 Wolf Creek Rd., Coldspring 77331): Park Rules "All wastewater (gray or black) must be disposed of properly in a sewer
  connection or at the dump station." The Recreation section's related pages are all Wolf Creek Park pages (TRA's one full-service camping facility).
  Reservations page: "Wolf Creek Park's camping season is March 1 through Nov. 30." (park season; documented as the seasonal answer).
Not added: Sabine River Authority of Texas parks (all 19 SRA-TX recreation-area pages checked; none mention a dump station); Brazoria County parks
(San Luis Pass and Quintana Beach RV pages and all other park pages; no dump mention); City of Lamesa RV Parking Area (still no location published);
Crosbyton (City recreation page names no dump station; dump claim is on a tourism site); Bowie Pelham Park (City pages name no dump station);
Perryton, Slaton, Big Spring Comanche Trail Park city pages (no dump mention); USACE Fort Worth District Corps-park pages rechecked (Town Bluff =
Steinhagen Sandy Creek/Magnolia Ridge, already listed; Navarro Brushie Prairie lists no dump station); TPWD parks-map (no new dump_station park;
Barton Warnock remains withheld).
Unknowns stay unknown: dump fee, potable water, non-guest access, dump hours, payment (card-only rule is for reservations), big-rig access."""
from pathlib import Path
import json,hashlib,re
ROOT=Path(__file__).resolve().parents[1]; D='2026-12-18'
sp=lambda t: re.sub(r'\s+',' ',t)
def load(p):
  return sp((ROOT/p).read_text())
def src(url,p,ev,supports):
  sha=hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
  return {'url':url,'snapshot':p,'sha256':sha,'capture_method':f'Direct HTTPS request to the public official TRA page on {D}; visible text frozen.','type':'local_government','supports':supports,'evidence':ev}
U='https://trinityra.org/recreation/'
ur=U+'park_rules.php'; pr=f'research/tra-wolf-creek-park-rules-{D}.txt'; tr=load(pr)
sr='All wastewater (gray or black) must be disposed of properly in a sewer connection or at the dump station.'; assert sr in tr
sw='Swimming is permitted only in the designated swimming area at Wolf Creek Park.'; assert sw in tr
um=U+'campsite_map.php'; pm=f'research/tra-wolf-creek-campsite-map-{D}.txt'; tm=load(pm)
am='Wolf Creek Park 21 Wolf Creek Rd. Coldspring, Texas 77331 936-653-4312'; assert am in tm
us=U+'reservations.php'; ps=f'research/tra-wolf-creek-reservations-{D}.txt'; ts=load(ps)
ss="Wolf Creek Park's camping season is March 1 through Nov. 30."; assert ss in ts
du='You may purchase a Day Pass Monday (providing the Monday is not a holiday) through Thursday for day use at $5.00 per person.'; assert du in ts
out=[{'id':'tra-wolf-creek-park','property_name':'Wolf Creek Park (Trinity River Authority, Lake Livingston)','name':'Wolf Creek Park (Trinity River Authority, Lake Livingston) — RV dump station','operator':'Trinity River Authority of Texas (TRA)','source_type':'local_government','state':'Texas','state_code':'TX','city':'Coldspring',
  'address':{'street':'21 Wolf Creek Rd.','city':'Coldspring','region':'TX','postal_code':'77331','country':'US','precision':'Park address published on the TRA Wolf Creek Park Campsite Map page (“Wolf Creek Park 21 Wolf Creek Rd. Coldspring, Texas 77331”); the exact dump-station location within the park is not published. Park phone 936-653-4312.'},
  'last_checked':D,'verification_scope':'Official Trinity River Authority Wolf Creek Park rules require wastewater to be disposed of “in a sewer connection or at the dump station.” Not an on-site inspection or confirmation that it is open today. One record per property.',
  'park_status':'Operating status not confirmed; check operator','alerts':[],'source_url':ur,'operator_url':U+'wolf_creek_park.php',
  'sources':[
    src(ur,pr,f'TRA Wolf Creek Park Rules: “{sr}” The same rules name the park (“{sw}”), and the Recreation section’s related pages are Wolf Creek Park pages.',['dump_station']),
    src(um,pm,f'TRA Wolf Creek Park Campsite Map page, Directions: “{am}”.',['location']),
    src(us,ps,f'TRA Wolf Creek Park Reservations page: “{ss}” Day use: “{du}” (a day-use pass, not a statement about dump-station use by non-campers). No dump fee, dump hours or non-camper dump rule is published.',['seasonal','park_information'])],
  'question_overrides':{'seasonal':{'status':'documented','answer':'TRA: “Wolf Creek Park\'s camping season is March 1 through Nov. 30.” (park camping season; a separate dump-station season is not stated).','source_url':us}}}]
(ROOT/f'research/additional-stations-{D}.json').write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
print('records',len(out))
