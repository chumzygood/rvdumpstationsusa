"""Dec 6 2026: Texas city-owned RV dump stations from official City pages, frozen as text in research/<id>-2026-12-06.txt (+ sha256):
- City of Brady, Richards Park (1370 Memory Lane, Brady 76825): City fee schedule page lists "Dumping Station Fee $10 per vehicle
  and/or camping shelter" (direct request 2026-12-06).
- City of Brady, Brady Lake (724 Fife Street, Brady 76825): City fee schedule page lists "Dump Station Fee $10 per use" (direct request 2026-12-06).
- City of Wichita Falls, Wichita Bend RV Park (300 Central Freeway): "A dump station is located at the south end of the park."
  (the City server returned 403 to a direct request, so the public page was read via web fetch and frozen).
Unknowns stay unknown: the $10 fees are published dump fees; Brady Lake store hours are not assumed to be dump hours; the Wichita
Falls $20 site fee is a camping fee, not a dump fee."""
from pathlib import Path
import json,hashlib,re
ROOT=Path(__file__).resolve().parents[1]; D='2026-12-06'
out=[]
def src(url,p,ev,supports,method=None):
  sha=hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
  return {'url':url,'snapshot':p,'sha256':sha,'capture_method':method or f'Direct HTTPS request to the public official page on {D}; visible text frozen.','type':'local_government','supports':supports,'evidence':ev}
sp=lambda t: re.sub(r'\s+',' ',t)
# City of Brady - Richards Park
u='https://www.bradytx.us/956/Richards-Park'; p=f'research/brady-richards-park-{D}.txt'; t=sp((ROOT/p).read_text())
s='Dumping Station Fee $10 per vehicle and/or camping shelter'; assert s in t
assert 'Richards Park Physical Address 1370 Memory Lane Brady, TX 76825' in t
out.append({'id':'brady-richards-park','property_name':'Richards Park (City of Brady)','name':'Richards Park (City of Brady) — RV dump station','operator':'City of Brady','source_type':'local_government','state':'Texas','state_code':'TX','city':'Brady',
  'address':{'street':'1370 Memory Lane','city':'Brady','region':'TX','postal_code':'76825','country':'US','precision':'Park physical address published on the City page; verify the dump-station location on site.'},'last_checked':D,
  'verification_scope':'Official City of Brady fee schedule for Richards Park lists a dumping station fee. Not an on-site inspection or confirmation that it is open today.',
  'park_status':'Operating status not confirmed; check operator','alerts':[],'source_url':u,'operator_url':u,
  'sources':[src(u,p,f'City of Brady Fee Schedule, Richards Park (effective October 1, 2025): “{s}”. RV space fees ($25 per day) are camping fees; no dump hours or non-camper rule is published.',['dump_station','location','fee'])],
  'question_overrides':{'fee':{'status':'documented','answer':'$10 per vehicle and/or camping shelter (City of Brady fee schedule, effective October 1, 2025).','source_url':u}}})
# City of Brady - Brady Lake
u='https://www.bradytx.us/955/Brady-Lake'; p=f'research/brady-lake-{D}.txt'; t=sp((ROOT/p).read_text())
s='Dump Station Fee $10 per use'; assert s in t
assert 'Brady Lake Physical Address 724 Fife Street Brady, TX 76825' in t
out.append({'id':'brady-lake-city-of-brady','property_name':'Brady Lake (City of Brady)','name':'Brady Lake (City of Brady) — RV dump station','operator':'City of Brady','source_type':'local_government','state':'Texas','state_code':'TX','city':'Brady',
  'address':{'street':'724 Fife Street','city':'Brady','region':'TX','postal_code':'76825','country':'US','precision':'Brady Lake physical address published on the City page; verify the dump-station location on site.'},'last_checked':D,
  'verification_scope':'Official City of Brady fee schedule for Brady Lake lists a dump station fee. Not an on-site inspection or confirmation that it is open today.',
  'park_status':'Operating status not confirmed; check operator','alerts':[],'source_url':u,'operator_url':u,
  'sources':[src(u,p,f'City of Brady Fee Schedule, Brady Lake (effective October 1, 2025), Other Brady Lake Fees: “{s}”. The page\'s winter/summer hours are not assumed to be dump-station hours.',['dump_station','location','fee'])],
  'question_overrides':{'fee':{'status':'documented','answer':'$10 per use (City of Brady fee schedule for Brady Lake, effective October 1, 2025).','source_url':u}}})
# City of Wichita Falls - Wichita Bend RV Park (web fetch; direct request 403)
u='https://www.wichitafallstx.gov/274/RV-Park'; p=f'research/wichita-bend-rv-park-{D}.txt'; t=sp((ROOT/p).read_text())
s='A dump station is located at the south end of the park.'; assert s in t
assert 'Wichita Bend RV Park 300 Central Freeway (I-44 at Texas Tourist Information Exit)' in t
out.append({'id':'wichita-falls-wichita-bend-rv-park','property_name':'Wichita Bend RV Park (City of Wichita Falls)','name':'Wichita Bend RV Park (City of Wichita Falls) — RV dump station','operator':'City of Wichita Falls Parks and Recreation','source_type':'local_government','state':'Texas','state_code':'TX','city':'Wichita Falls',
  'address':{'street':'300 Central Freeway','city':'Wichita Falls','region':'TX','postal_code':None,'country':'US','precision':'The City page gives “300 Central Freeway (I-44 at Texas Tourist Information Exit)” with no ZIP; the dump station is at the south end of the park.'},'last_checked':D,
  'verification_scope':'Official City of Wichita Falls page says a dump station is at the south end of the RV park. Not an on-site inspection or confirmation that it is open today.',
  'park_status':'Operating status not confirmed; check operator','alerts':[],'source_url':u,'operator_url':u,
  'sources':[src(u,p,f'City of Wichita Falls RV Park page: “{s}” The $20 per site per night user fee is a camping fee; no dump-only fee, hours or non-camper rule is published. Phone 940-761-7491.',['dump_station','location'],
    method=f'The City server returned 403 to a direct request on {D}; the public official page was read via web fetch and its visible text frozen.')],
  'question_overrides':{}})
(ROOT/f'research/additional-stations-{D}.json').write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
print('records',len(out))
