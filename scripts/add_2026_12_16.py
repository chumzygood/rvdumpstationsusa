"""Dec 16 2026: one Texas city-owned property from the official City of Lewisville ("Play Lewisville") RV Campground page. The City server returned 403
to direct requests, so the public page was read via web fetch on 2026-12-16 and frozen as research/lewisville-lake-park-rv-campground-2026-12-16.txt (+ sha256):
- Lake Park RV Campground (1900 Kingfisher Drive, Lewisville): "Amenities include: … free dumping station …". Fee documented as free (listed among
  campground amenities; whether non-campers may use it is not stated, so non-guest access stays unknown).
Not added today: Love's I-20 stops cited by a private RV park blog (already checked on loves.com); KOA/RV-park blog claims (not operator dump statements).
Unknowns stay unknown: non-guest access, potable water, dump hours, season, big-rig access."""
from pathlib import Path
import json,hashlib,re
ROOT=Path(__file__).resolve().parents[1]; D='2026-12-16'
sp=lambda t: re.sub(r'\s+',' ',t)
u='https://www.cityoflewisville.com/facilities/rv-campground'; p=f'research/lewisville-lake-park-rv-campground-{D}.txt'; t=sp((ROOT/p).read_text())
a='The Lake Park RV Campground is located at 1900 Kingfisher Drive.'; assert a in t
s='Amenities include: 2 restroom/shower facilities coin-operated washer/dryers free dumping station free wi-fi'; assert s in t
pay='All fees are payable upon arrival and may be paid by credit card only.'; assert pay in t
ph='Make a reservation by calling 972.219.3742'; assert ph in t
sha=hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
M=f'City server returned 403 to direct requests; the public official page was read via web fetch on {D} and its visible text frozen.'
out=[{'id':'lewisville-lake-park-rv-campground','property_name':'Lake Park RV Campground (City of Lewisville)','name':'Lake Park RV Campground (City of Lewisville) — RV dump station','operator':'City of Lewisville Parks and Recreation','source_type':'local_government','state':'Texas','state_code':'TX','city':'Lewisville',
  'address':{'street':'1900 Kingfisher Drive','city':'Lewisville','region':'TX','postal_code':None,'country':'US','precision':'Campground address published on the City page (“The Lake Park RV Campground is located at 1900 Kingfisher Drive.”); ZIP not published there. Campground phone 972.219.3742.'},
  'last_checked':D,'verification_scope':'Official City of Lewisville RV Campground page lists a free dumping station among the Lake Park RV Campground amenities. Not an on-site inspection or confirmation that it is open today. One record per property.',
  'park_status':'Operating status not confirmed; check operator','alerts':[],'source_url':u,'operator_url':u,
  'sources':[{'url':u,'snapshot':p,'sha256':sha,'capture_method':M,'type':'local_government','supports':['dump_station','location','fee'],
    'evidence':f'City of Lewisville RV Campground page: “{a}” … “{s}” … “{ph}”. Campsite fees are paid by credit card (“{pay}”); no dump hours or non-camper rule is published.'}],
  'question_overrides':{'fee':{'status':'documented','answer':'City of Lewisville lists a “free dumping station” among the Lake Park RV Campground amenities (whether non-campers may use it is not stated).','source_url':u}}}]
(ROOT/f'research/additional-stations-{D}.json').write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
print('records',len(out))
