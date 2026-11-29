"""Nov 29 2026: Pilot Flying J travel centers in Texas whose official, location-specific operator pages
(pilotcompany.com/locations/...) list "RV Dump Station" in that location's own amenities array. Pages were captured
by direct HTTPS request on 2026-11-29; the location record (address, status, amenities) is frozen as text in
research/pfj-<id>-2026-11-29.txt. Only locations whose operator status is "Open" and that are company travel
centers (not dealers) were added. Store hours and payment types are not assumed to apply to dumping.
Unknowns stay unknown."""
from pathlib import Path
import json,hashlib,re
ROOT=Path(__file__).resolve().parents[1]; D='2026-11-29'
SPEC=[
 ('737','Flying J Travel Center','https://pilotcompany.com/locations/us/tx/san-antonio/1815-n-foster-rd','San Antonio','1815 N Foster Rd','78244','I-10, Exit 583'),
 ('729','Flying J Travel Center','https://pilotcompany.com/locations/us/tx/houston/15919-north-fwy','Houston','15919 North Fwy','77090','I-45, Exit 64'),
 ('730','Flying J Travel Center','https://pilotcompany.com/locations/us/tx/laredo/1011-beltway-pkwy','Laredo','1011 Beltway Pkwy','78045','I-35, Exit 12B/13'),
 ('553','Flying J Travel Center','https://pilotcompany.com/locations/us/tx/fort-stockton/2571-n-front-st','Fort Stockton','2571 N Front St','79735','I-10, Exit 259'),
 ('728','Flying J Travel Center','https://pilotcompany.com/locations/us/tx/el-paso/1301-horizon-blvd','El Paso','1301 Horizon Blvd','79928','I-10, Exit 37'),
 ('739','Pilot Travel Center','https://pilotcompany.com/locations/us/tx/waco/2409-s-new-rd','Waco','2409 S New Rd','76711','I-35, Exit 331'),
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
