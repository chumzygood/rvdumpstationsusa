"""Dec 10 2026: one Texas RV dump station from official City of Kerrville pages, frozen in research/kerrville-schreiner-park-*-2026-12-10.txt (+ sha256), captured by direct HTTPS request on 2026-12-10:
- Kerrville-Schreiner Park (City of Kerrville Parks and Recreation), 2385 Bandera Highway, Kerrville 78028. RV and Tent Sites page: Mountain View Loop water-only sites have "Dump station nearby."
  KSP Fees PDF (https://www.kerrvilletx.gov/831/KSP-Fees): "Trailer Dump Station Fee $25.00 For RVs not registered as overnight guests."
Unknowns stay unknown: dump fee for registered campers, hours of the dump station itself, potable water, payment, big-rig access."""
from pathlib import Path
import json,hashlib,re
ROOT=Path(__file__).resolve().parents[1]; D='2026-12-10'
out=[]
sha=lambda p: hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
sp=lambda t: re.sub(r'\s+',' ',t)
M=f'Direct HTTPS request to the public official page on {D}; visible text frozen.'
u1='https://www.kerrvilletx.gov/1742/RV-and-Tent-Sites'; p1=f'research/kerrville-schreiner-park-rv-sites-{D}.txt'; t1=sp((ROOT/p1).read_text())
s1='30-amp Hook-Up (Water only) Hillside Mountain View Loop Pull-thru and back-in RV sites. Dump station nearby.'; assert s1 in t1
u2='https://www.kerrvilletx.gov/831/KSP-Fees'; p2=f'research/kerrville-schreiner-park-fees-{D}.txt'; t2=sp((ROOT/p2).read_text())
s2='Trailer Dump Station Fee $25.00 For RVs not registered as overnight guests.'; assert s2 in t2
assert '2385 Bandera Highway; Kerrville, Texas 78028' in t2
u3='https://www.kerrvilletx.gov/318/Kerrville-Schreiner-Park'; p3=f'research/kerrville-schreiner-park-home-{D}.txt'; t3=sp((ROOT/p3).read_text())
s3='Visit Us 2385 Bandera Highway Kerrville, Texas 78028 (830) 257-7300 kerrpark@kerrvilletx.gov Hours of Operation Monday - Sunday 8:00 a.m. - 5:00 p.m. Open seven days a week, excluding holidays.'; assert s3 in t3
src=lambda u,p,ev,sup,m=M: {'url':u,'snapshot':p,'sha256':sha(p),'capture_method':m,'type':'local_government','supports':sup,'evidence':ev}
out.append({'id':'kerrville-schreiner-park','property_name':'Kerrville-Schreiner Park (City of Kerrville)','name':'Kerrville-Schreiner Park — RV dump station','operator':'City of Kerrville Parks and Recreation','source_type':'local_government','state':'Texas','state_code':'TX','city':'Kerrville',
  'address':{'street':'2385 Bandera Highway','city':'Kerrville','region':'TX','postal_code':'78028','country':'US','precision':'Park address published by the City; the dump station is near the Hillside Mountain View Loop per the City RV sites page. Verify on site.'},'last_checked':D,
  'verification_scope':'Official City of Kerrville pages list a dump station at Kerrville-Schreiner Park and a trailer dump station fee for RVs not registered as overnight guests. Not an on-site inspection or confirmation that it is open today.',
  'park_status':'Operating status not confirmed; check operator','alerts':[],'source_url':u1,'operator_url':u3,
  'sources':[src(u1,p1,f'City of Kerrville RV and Tent Sites page: “{s1}”',['dump_station']),
             src(u2,p2,f'City of Kerrville KSP Fees PDF (text extracted with pdftotext): “{s2}” Header: “2385 Bandera Highway; Kerrville, Texas 78028”.',['fee','non_guest_access','location'],f'Direct HTTPS request to the public official PDF on {D}; text extracted with pdftotext -layout and frozen.'),
             src(u3,p3,f'City of Kerrville Kerrville-Schreiner Park page: “{s3}” (park office hours; dump-station hours are not published).',['location','park_information'])],
  'question_overrides':{'fee':{'status':'documented','answer':'$25 trailer dump station fee for RVs not registered as overnight guests (City of Kerrville KSP Fees). A fee for registered campers is not published.','source_url':u2},
                        'non_guest_access':{'status':'documented','answer':'Yes, for a $25 trailer dump station fee; the City fee schedule lists it for RVs not registered as overnight guests.','source_url':u2}}})
(ROOT/f'research/additional-stations-{D}.json').write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
print('records',len(out))
