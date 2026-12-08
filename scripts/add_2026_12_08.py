"""Dec 8 2026: Texas city-owned RV dump stations from official City pages, frozen as text in research/<id>-2026-12-08.txt (+ sha256),
all captured by direct HTTPS request on 2026-12-08:
- City of Muleshoe, Ray and Donna West Free RV Park (1918 W American Blvd / U.S. Hwy 84): "Free Sewage Dump Station: A sewage dump station is
  provided on site for RVs needing the facility. It is not to be used as a campsite."
- City of Pampa, RV Park at Recreation Park: "Two sanitary dump stations are located northeast of the group shelter building."
  (page footer lists Parks & Rec information at 100 rv Dr, Pampa, TX 79065).
Unknowns stay unknown: Muleshoe's 3-free-nights rule is a camping rule; Pampa's $15/$20 nightly fees are RV-site fees, not a dump fee."""
from pathlib import Path
import json,hashlib,re
ROOT=Path(__file__).resolve().parents[1]; D='2026-12-08'
out=[]
def src(url,p,ev,supports,method=None):
  sha=hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
  return {'url':url,'snapshot':p,'sha256':sha,'capture_method':method or f'Direct HTTPS request to the public official page on {D}; visible text frozen.','type':'local_government','supports':supports,'evidence':ev}
sp=lambda t: re.sub(r'\s+',' ',t)
# City of Muleshoe - Ray and Donna West Free RV Park
u='https://www.city-of-muleshoe.com/explore/ray_and_donna_west_free_rv_park.php'; p=f'research/muleshoe-ray-and-donna-west-free-rv-park-{D}.txt'; t=sp((ROOT/p).read_text())
s='Free Sewage Dump Station: A sewage dump station is provided on site for RVs needing the facility. It is not to be used as a campsite.'; assert s in t
loc='The Ray and Donna West Free RV Park is operated by the Muleshoe Heritage Foundation and the City of Muleshoe and is located at 1918 W American Blvd. (U.S. Hwy 84).'; assert loc in t
assert 'Muleshoe City Hall located at 215 South 1st Street. 806-272-4528.' in t
out.append({'id':'muleshoe-ray-and-donna-west-free-rv-park','property_name':'Ray and Donna West Free RV Park (City of Muleshoe)','name':'Ray and Donna West Free RV Park (City of Muleshoe) — RV dump station','operator':'Muleshoe Heritage Foundation and the City of Muleshoe','source_type':'local_government','state':'Texas','state_code':'TX','city':'Muleshoe',
  'address':{'street':'1918 W American Blvd (U.S. Hwy 84)','city':'Muleshoe','region':'TX','postal_code':None,'country':'US','precision':'RV park street address published on the City page (no ZIP given); verify the dump-station location on site.'},'last_checked':D,
  'verification_scope':'Official City of Muleshoe RV park page says a free sewage dump station is provided on site. Not an on-site inspection or confirmation that it is open today.',
  'park_status':'Operating status not confirmed; check operator','alerts':[],'source_url':u,'operator_url':u,
  'sources':[src(u,p,f'City of Muleshoe Ray and Donna West Free RV Park page: “{loc}” “{s}” Camper spaces are free for 3 consecutive nights (extended stays $25/day by permit at City Hall, 215 South 1st Street, 806-272-4528); no dump hours are published.',['dump_station','location','fee'])],
  'question_overrides':{'fee':{'status':'documented','answer':'Free (City of Muleshoe: “Free Sewage Dump Station”).','source_url':u}}})
# City of Pampa - RV Park at Recreation Park
u='https://www.cityofpampa.org/departments/community_services/recreation/recreation_park/rv_park.php'; p=f'research/pampa-recreation-park-rv-park-{D}.txt'; t=sp((ROOT/p).read_text())
s='Two sanitary dump stations are located northeast of the group shelter building.'; assert s in t
loc="Pampa's RV/Camping Site is located on the west side of Recreation Park"; assert loc in t
ad='PARKS & REC INFORMATION 100 rv Dr, Pampa, TX 79065 (806) 669-1044'; assert ad in t
fee='$15.00/night (Sunday through Thursday nights) $20.00/night (Friday or Saturday nights)'; assert fee in t
out.append({'id':'pampa-recreation-park-rv-park','property_name':'RV Park at Recreation Park (City of Pampa)','name':'RV Park at Recreation Park (City of Pampa) — RV dump stations','operator':'City of Pampa Parks and Recreation','source_type':'local_government','state':'Texas','state_code':'TX','city':'Pampa',
  'address':{'street':'100 RV Dr','city':'Pampa','region':'TX','postal_code':'79065','country':'US','precision':f'Address from the page footer (“{ad}”); the page says “{loc}” and the dump stations are northeast of the group shelter building.'},'last_checked':D,
  'verification_scope':'Official City of Pampa RV Park page says two sanitary dump stations are in the park. Not an on-site inspection or confirmation that they are open today.',
  'park_status':'Operating status not confirmed; check operator','alerts':[],'source_url':u,'operator_url':u,
  'sources':[src(u,p,f'City of Pampa RV Park page: “{loc}” … “{s}” RV-site fees are “{fee}” (camping fees, not a dump fee); no dump-only fee, hours or non-camper rule is published. Parks & Rec (806) 669-1044.',['dump_station','location'])],
  'question_overrides':{}})
(ROOT/f'research/additional-stations-{D}.json').write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
print('records',len(out))
