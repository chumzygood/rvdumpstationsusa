"""Dec 7 2026: Texas city-owned RV dump stations from official City pages, frozen as text in research/<id>-2026-12-07.txt (+ sha256),
all captured by direct HTTPS request on 2026-12-07:
- City of Victoria, RV Park (2005 N Vine Street, Victoria 77901): City facility page lists "Dump Station usage (per use): $3".
- City of Dumas, Texhoma Park: "Texhoma Park offers an electric hookup, a dump station, water station..." (no street address published;
  the City gives directions from Highway 287 North to 87 West).
- City of Levelland, Levelland R.V. Park (south of Levelland on Highway 385, adjacent to Levelland Municipal Airport): "Free Sewage Dump
  Station: A sewage dump station is provided on site for campers entering or leaving the park."
Unknowns stay unknown: Victoria's $15 nightly rate is a camping fee; Dumas parks-office hours are not dump hours; Levelland's wording
("for campers entering or leaving the park") is quoted, not turned into a non-camper rule."""
from pathlib import Path
import json,hashlib,re
ROOT=Path(__file__).resolve().parents[1]; D='2026-12-07'
out=[]
def src(url,p,ev,supports,method=None):
  sha=hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
  return {'url':url,'snapshot':p,'sha256':sha,'capture_method':method or f'Direct HTTPS request to the public official page on {D}; visible text frozen.','type':'local_government','supports':supports,'evidence':ev}
sp=lambda t: re.sub(r'\s+',' ',t)
# City of Victoria - RV Park
u='https://www.victoriatx.org/facilities/facility/details/RV-Park-26'; p=f'research/victoria-rv-park-city-of-victoria-{D}.txt'; t=sp((ROOT/p).read_text())
s='Dump Station usage (per use): $3'; assert s in t
assert 'RV Park 2005 N Vine Street Victoria, TX 77901 Contact Victoria Parks and Recreation 361-485-3200' in t
out.append({'id':'victoria-rv-park-city-of-victoria','property_name':'RV Park (City of Victoria)','name':'RV Park (City of Victoria) — RV dump station','operator':'City of Victoria Parks and Recreation','source_type':'local_government','state':'Texas','state_code':'TX','city':'Victoria',
  'address':{'street':'2005 N Vine Street','city':'Victoria','region':'TX','postal_code':'77901','country':'US','precision':'RV park address published on the City facility page; verify the dump-station location on site.'},'last_checked':D,
  'verification_scope':'Official City of Victoria facility page lists a per-use dump station fee at the City RV Park. Not an on-site inspection or confirmation that it is open today.',
  'park_status':'Operating status not confirmed; check operator','alerts':[],'source_url':u,'operator_url':u,
  'sources':[src(u,p,f'City of Victoria RV Park facility page, Fees: “Nightly rate with full utilities: $15 {s}”. The $15 nightly rate is a camping fee; the page lists “Hours Monday through Sunday” without times, and no non-camper rule is published. Victoria Parks and Recreation 361-485-3200.',['dump_station','location','fee'])],
  'question_overrides':{'fee':{'status':'documented','answer':'$3 per use (City of Victoria RV Park facility page: “Dump Station usage (per use): $3”).','source_url':u}}})
# City of Dumas - Texhoma Park
u='https://www.ci.dumas.tx.us/community/recreation/texhoma_park.php'; p=f'research/dumas-texhoma-park-{D}.txt'; t=sp((ROOT/p).read_text())
s='Texhoma Park offers an electric hookup, a dump station, water station, a picnic area and swings for the children.'; assert s in t
dr='Highway 287 North to 87 West approximately 5/10 mile (just before the railroad tracks) turn right.'; assert dr in t
assert "That's why we offer a complementary 24-hour overnight stay at our RV park." in t
out.append({'id':'dumas-texhoma-park','property_name':'Texhoma Park (City of Dumas)','name':'Texhoma Park (City of Dumas) — RV dump station','operator':'City of Dumas Parks and Recreation','source_type':'local_government','state':'Texas','state_code':'TX','city':'Dumas',
  'address':{'street':None,'city':'Dumas','region':'TX','postal_code':None,'country':'US','precision':f'The City page gives no street address, only directions: “{dr}” Call Parks Director Tomas Carter at (806) 934-0837.'},'last_checked':D,
  'verification_scope':'Official City of Dumas Texhoma Park page says the park offers a dump station. Not an on-site inspection or confirmation that it is open today.',
  'park_status':'Operating status not confirmed; check operator','alerts':[],'source_url':u,'operator_url':u,
  'sources':[src(u,p,f'City of Dumas Texhoma Park page: “{s}” The City offers “a complementary 24-hour overnight stay at our RV park” (first come, first served); no dump-only fee, hours or non-camper rule is published. Parks Director (806) 934-0837 (Mon–Thu 7am–5pm, Fri 7am–noon office hours).',['dump_station','location'])],
  'question_overrides':{}})
# City of Levelland - Levelland R.V. Park
u='https://www.levellandtexas.org/315/Levelland-RV-Park'; p=f'research/levelland-rv-park-{D}.txt'; t=sp((ROOT/p).read_text())
s='Free Sewage Dump Station: A sewage dump station is provided on site for campers entering or leaving the park.'; assert s in t
loc='The RV Park is located south of Levelland on Highway 385, adjacent to Levelland Municipal Airport'; assert loc in t
assert 'However, campers cannot be set up at the dump station and there can be no direct hookup to the dump station from a parked camper.' in t
out.append({'id':'levelland-rv-park','property_name':'Levelland R.V. Park (City of Levelland)','name':'Levelland R.V. Park (City of Levelland) — RV dump station','operator':'City of Levelland','source_type':'local_government','state':'Texas','state_code':'TX','city':'Levelland',
  'address':{'street':None,'city':'Levelland','region':'TX','postal_code':None,'country':'US','precision':f'The City page says: “{loc}” (no street number or ZIP). City Hall 806-894-0113.'},'last_checked':D,
  'verification_scope':'Official City of Levelland RV Park page says a free sewage dump station is provided on site. Not an on-site inspection or confirmation that it is open today.',
  'park_status':'Operating status not confirmed; check operator','alerts':[],'source_url':u,'operator_url':u,
  'sources':[src(u,p,f'City of Levelland R.V. Park page: “{s} However, campers cannot be set up at the dump station and there can be no direct hookup to the dump station from a parked camper.” Camper spaces are free for up to 3 nights (Ordinance 1094, May 5, 2025); no dump hours are published, and the “campers entering or leaving the park” wording is quoted rather than read as a rule for other visitors.',['dump_station','location','fee'])],
  'question_overrides':{'fee':{'status':'documented','answer':'Free (City of Levelland: “Free Sewage Dump Station”).','source_url':u}}})
(ROOT/f'research/additional-stations-{D}.json').write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
print('records',len(out))
