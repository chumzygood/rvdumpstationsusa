"""Dec 11 2026: two Texas RV dump stations from the official USACE Fort Worth District Granger Lake Corps Parks page, frozen in
research/usace-granger-corpsparks-2026-12-11.txt (+ sha256), captured by direct HTTPS request on 2026-12-11:
- Taylor Park — Granger Lake and Willis Creek Park — Granger Lake. The page says Wilson H. Fox, Taylor and Willis Creek parks "offer camping in class A
  campgrounds" with these amenities centrally located: "Dump Station (dumping of gray water on ground is prohibited)". Wilson H. Fox is already listed.
Unknowns stay unknown: dump fee, potable water at the dump, non-guest access, seasonality of the dump itself, hours (only park entrance hours are published), payment, big-rig access."""
from pathlib import Path
import json,hashlib,re
ROOT=Path(__file__).resolve().parents[1]; D='2026-12-11'
sha=lambda p: hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
sp=lambda t: re.sub(r'\s+',' ',t)
u='https://www.swf-wc.usace.army.mil/granger/Recreation/Parks/Corpsparks.shtml'; p=f'research/usace-granger-corpsparks-{D}.txt'; t=sp((ROOT/p).read_text())
s1='Wilson H. Fox, Taylor, and Willis Creek Parks Three parks that offer camping in class A campgrounds. These parks have the following amenities centrally located: - Restrooms with showers, hot water and flush toilets - Dump Station (dumping of gray water on ground is prohibited)'; assert s1 in t
s2='Park entrance hours are from 6:00am - 10:00pm.'; assert s2 in t
s3='Taylor Park Campground: 48 Class A campsites'; assert s3 in t
s4='Willis Creek Park Campground: 27 Class A campsites, 4 with full sewer hookups. (Year Round)'; assert s4 in t
s5='contact the project office at (512)859-2668'; assert s5 in t
M=f'Direct HTTPS request to the official USACE page on {D}; visible text frozen.'
def rec(id_,park,extra):
  return {'id':id_,'property_name':f'{park} — Granger Lake','name':f'{park} — Granger Lake — RV dump station','operator':'U.S. Army Corps of Engineers','source_type':'federal_usace','state':'Texas','state_code':'TX','city':'Granger Lake area',
    'address':{'street':None,'city':'Granger Lake area','region':'TX','postal_code':None,'country':'US','precision':'Street address not confirmed. This is a lake-area listing, not a municipal-city or precise-entrance claim; follow the official operator directions (Granger Lake project office (512) 859-2668).'},
    'last_checked':D,'verification_scope':'Official USACE Granger Lake Corps Parks page lists a centrally located dump station at this Class A campground. Not an on-site inspection or confirmation that it is open today. One record per property, not per lane or physical outlet.',
    'park_status':'Operating status not confirmed; check operator','alerts':[],'source_url':u,'operator_url':u,
    'sources':[{'url':u,'snapshot':p,'sha256':sha(p),'capture_method':M,'type':'federal_usace','supports':['dump_station','location','park_information'],
      'evidence':f'USACE Granger Lake Corps Parks page: “{s1}” “{extra}” “{s2}” (park entrance hours; dump-station hours are not published).'}]}
out=[rec('usace-granger-taylor-park','Taylor Park',s3),rec('usace-granger-willis-creek-park','Willis Creek Park',s4)]
(ROOT/f'research/additional-stations-{D}.json').write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
print('records',len(out))
