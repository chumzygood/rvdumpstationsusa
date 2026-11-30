"""Nov 30 2026: Pilot Flying J travel centers in Texas whose official, location-specific operator pages
(pilotcompany.com/locations/...) list "RV Dump Station" in that location's own amenities array. Pages were captured
by direct HTTPS request on 2026-11-30; the location record (address, status, amenities) is frozen as text in
research/pfj-<id>-2026-11-30.txt. Only locations whose operator status is "Open" and that are company travel
centers (not dealers) were added. Store hours and payment types are not assumed to apply to dumping.
Unknowns stay unknown."""
from pathlib import Path
import json,hashlib,re
ROOT=Path(__file__).resolve().parents[1]; D='2026-11-30'
SPEC=[
 ('726','Pilot Travel Center','https://pilotcompany.com/locations/us/tx/dallas/7425-bonnie-view-rd','Dallas','7425 Bonnie View Rd','75241','I-20, Exit 472'),
 ('434','Pilot Travel Center','https://pilotcompany.com/locations/us/tx/fort-worth/2400-alliance-gateway-fwy','Fort Worth','2400 Alliance Gateway Fwy','76177','I-35, Exit 65'),
 ('436','Pilot Travel Center','https://pilotcompany.com/locations/us/tx/amarillo/715-s-lakeside-dr','Amarillo','715 S Lakeside Dr','79118','I-40, Exit 75'),
 ('723','Flying J Travel Center','https://pilotcompany.com/locations/us/tx/amarillo/9601-e-i-40','Amarillo','9601 E I-40','79118','I-40, Exit 76'),
 ('467','Pilot Travel Center','https://pilotcompany.com/locations/us/tx/san-antonio/4105-s-loop-1604-e','San Antonio','4105 S Loop 1604 E','78264','I-37, Exit 125'),
 ('725','Pilot Travel Center','https://pilotcompany.com/locations/us/tx/baytown/1876-east-fwy','Baytown','1876 East Fwy','77521','I-10, Exit 789'),
 ('734','Flying J Travel Center','https://pilotcompany.com/locations/us/tx/new-caney/23412-tx-242','New Caney','23412 TX-242','77357','I-69/US-59, Exit 161'),
 ('740','Flying J Travel Center','https://pilotcompany.com/locations/us/tx/brookshire/204-waller-ave','Brookshire','204 Waller Ave','77423','I-10, Exit 732'),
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
