"""Dec 12 2026: two Texas public-agency properties from the official Brackenridge Recreation Complex site (owned and operated by the
Lavaca-Navidad River Authority, a Texas public agency; stored as local_government), captured by direct HTTPS request on 2026-12-12 and
frozen as research/lnra-brackenridge-*-2026-12-12.txt (+ sha256):
- Brackenridge Park & Campground (891 Brackenridge Parkway, Edna 77957) and Texana Park & Campground (46 Park Rd 1, Edna 77957).
  Camping Rates page: "There are four sanitary disposal stations. In Brackenridge Park, one is located at the entrance to the campground
  and one is at the exit of the campground. In Texana Park, one is located at the entrance/exit of the campground."
  About page: "The complex is owned and operated by the Lavaca-Navidad River Authority."
Not added: Pilot Flying J Jarrell #507 and Snyder #887 (operator pages list RV Dump Station but they are dealer locations, not company travel
centers); Anthony #724 (still "Temporary Closed"); TPWD parks-map (all dump_station parks listed except Barton Warnock, as before); USFS Texas
recreation pages (none name a dump station). Unknowns stay unknown: dump fee, non-guest access, hours, potable water."""
from pathlib import Path
import json,hashlib,re
ROOT=Path(__file__).resolve().parents[1]; D='2026-12-12'
sp=lambda t: re.sub(r'\s+',' ',t)
def src(url,p,ev,supports):
  sha=hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
  return {'url':url,'snapshot':p,'sha256':sha,'capture_method':f'Direct HTTPS request to the public official page on {D}; visible text frozen.','type':'local_government','supports':supports,'evidence':ev}
u='https://www.brackenridgepark.com/p/accommodations/camping-rates'; p=f'research/lnra-brackenridge-camping-rates-{D}.txt'; t=sp((ROOT/p).read_text())
ua='https://www.brackenridgepark.com/p/about'; pa=f'research/lnra-brackenridge-about-{D}.txt'; ta=sp((ROOT/pa).read_text())
s='There are four sanitary disposal stations. In Brackenridge Park, one is located at the entrance to the campground and one is at the exit of the campground. In Texana Park, one is located at the entrance/exit of the campground.'; assert s in t
own='The complex is owned and operated by the Lavaca-Navidad River Authority.'; assert own in ta
a1='Brackenridge Park & Campground: contact Us 361-782-5456 891 Brackenridge Parkway Edna, Texas 77957'; assert a1 in t
a2='Texana Park & Campground: contact Us 361-782-5718 46 Park Rd 1 Edna, Texas 77957'; assert a2 in t
def rec(id_,pname,street,phone,where):
  return {'id':id_,'property_name':pname,'name':pname+' — RV dump station','operator':'Lavaca-Navidad River Authority (LNRA)','source_type':'local_government','state':'Texas','state_code':'TX','city':'Edna',
    'address':{'street':street,'city':'Edna','region':'TX','postal_code':'77957','country':'US','precision':f'Campground address published on the official Brackenridge Recreation Complex site; the disposal station is {where}. Campground office {phone}.'},'last_checked':D,
    'verification_scope':'Official LNRA Brackenridge Recreation Complex Camping Rates page lists sanitary disposal stations at this campground. Not an on-site inspection or confirmation that it is open today. One record per property, not per lane or physical outlet.',
    'park_status':'Operating status not confirmed; check operator','alerts':[],'source_url':u,'operator_url':u,
    'sources':[src(u,p,f'Brackenridge Recreation Complex Camping Rates page: “{s}” No dump-only fee, hours or non-camper rule is published; campsite rates are not assumed to be dump fees.',['dump_station','location']),
               src(ua,pa,f'Brackenridge Recreation Complex About page: “{own}”',['operator'])],
    'question_overrides':{}}
out=[rec('lnra-brackenridge-park-campground','Brackenridge Park & Campground (LNRA, Lake Texana)','891 Brackenridge Parkway','361-782-5456','at the campground entrance and at the exit'),
     rec('lnra-texana-park-campground','Texana Park & Campground (LNRA, Lake Texana)','46 Park Rd 1','361-782-5718','at the campground entrance/exit')]
(ROOT/f'research/additional-stations-{D}.json').write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
print('records',len(out))
