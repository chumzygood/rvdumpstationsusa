"""Dec 1 2026: Pilot Flying J travel centers in Texas whose official, location-specific operator pages
(pilotcompany.com/locations/...) list "RV Dump Station" in that location's own amenities array. Pages were captured
by direct HTTPS request on 2026-12-01; the location record (address, status, amenities) is frozen as text in
research/pfj-<id>-2026-12-01.txt. Only locations whose operator status is "Open" and that are company travel
centers (not dealers) were added. Store hours and payment types are not assumed to apply to dumping.
Unknowns stay unknown."""
from pathlib import Path
import json,hashlib,re
ROOT=Path(__file__).resolve().parents[1]; D='2026-12-01'
SPEC=[
 ('431','Pilot Travel Center','https://pilotcompany.com/locations/us/tx/orange/2205-tx-62','Orange','2205 TX-62','77630','I-10, Exit 873'),
 ('735','Flying J Travel Center','https://pilotcompany.com/locations/us/tx/orange/7112-i-10-w','Orange','7112 I-10 W','77632','I-10, Exit 873'),
 ('580','Flying J Travel Center','https://pilotcompany.com/locations/us/tx/odessa/5900-e-i-20','Odessa','5900 E I-20','79766','I-20, Exit 121'),
 ('727','Flying J Travel Center','https://pilotcompany.com/locations/us/tx/edinburg/1305-e-monte-cristo-rd','Edinburg','1305 E Monte Cristo Rd','78542','I-69C, Exit 9'),
 ('733','Flying J Travel Center','https://pilotcompany.com/locations/us/tx/lubbock/602-4th-st','Lubbock','602 4th St','79401','I-27, Exit 4'),
 ('736','Flying J Travel Center','https://pilotcompany.com/locations/us/tx/pecos/100-e-pinehurst-st','Pecos','100 E Pinehurst St','79772','I-20, Exit 42'),
 ('738','Flying J Travel Center','https://pilotcompany.com/locations/us/tx/abilene/i-20-exit-277-101-n-fm-707','Abilene','I-20 Exit 277 101 N Fm 707','79563','I-20 & FM 707 Exit 277'),
 ('741','Flying J Travel Center','https://pilotcompany.com/locations/us/tx/wichita-falls/2311-old-jacksboro-hwy','Wichita Falls','2311 Old Jacksboro Hwy','76301','US-287 & Old Jacksboro Hwy'),
 ('1027','Pilot Travel Center','https://pilotcompany.com/locations/us/tx/vega/6555-us-385','Vega','6555 US-385','79092','I-40/US-385, Exit 36'),
 ('1059','Pilot Travel Center','https://pilotcompany.com/locations/us/tx/schulenburg/709-n-us-77','Schulenburg','709 N US-77','78956','I-10, Exit 674'),
 ('1206','Flying J Travel Center','https://pilotcompany.com/locations/us/tx/kermit/700-tx-302','Kermit','700 TX-302','79745','TX-302 & FM 313'),
]
out=[]
for num,brand,url,city,street,zip_,inter in SPEC:
  sid=f'pfj-{num}'; p=f'research/{sid}-{D}.txt'; t=(ROOT/p).read_text(); sha=hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
  assert f'locationId:"{num}",status:"Open"' in t and f'address1:"{street}"' in t and f'city:"{city}"' in t and f'postalCode:"{zip_}"' in t and 'state:"TX"' in t,sid
  am=t[t.index('amenities:[{offeringCode'):]; assert 'description:"RV Dump Station"' in am,sid
  assert re.search(r'primaryBusinessDescription:"'+re.escape(brand)+r'".{0,400}?isPrimaryLineOfBusiness:true',t),sid
  pname=f'{brand} #{num}'
  rec={'id':sid,'property_name':pname,'name':pname+' — RV dump station','operator':'Pilot Flying J','source_type':'travel_center_operator','state':'Texas','state_code':'TX','city':city,
       'address':{'street':street,'city':city,'region':'TX','postal_code':zip_,'country':'US','precision':f'Operator property address ({inter}); verify the dump-station entrance.'},'last_checked':D,
       'verification_scope':'Official operator lists the dump-station amenity for this location. Not an on-site inspection or confirmation that it is open today. One record per property, not per lane or physical outlet.',
       'park_status':'Operating status not confirmed; check operator','alerts':[],'source_url':url,'operator_url':url,
       'sources':[{'url':url,'snapshot':p,'sha256':sha,'capture_method':f'Direct HTTPS request to the public operator location page on {D}; the page\'s own location record (address, status, amenities) frozen as text.','type':'travel_center_operator','supports':['dump_station','location'],
                   'evidence':'Location-specific amenities list: RV Dump Station. Store hours and general payment types are not assumed to apply to dumping.'}],
       'question_overrides':{}}
  out.append(rec)
(ROOT/f'research/additional-stations-{D}.json').write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
print('records',len(out))
