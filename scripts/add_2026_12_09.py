"""Dec 9 2026: two Texas RV dump stations from official public pages, frozen in research/*-2026-12-09.* (+ sha256), captured by direct HTTPS request on 2026-12-09:
- TPWD Kickapoo Cavern State Park: today's TPWD parks-map directory record (idname=kickapoo-cavern) lists amenity dump_station, status "Open with alerts",
  address 20939 RR 674, Brackettville 78832. (The Nov 10 snapshot had the park Closed, so it was not audited then.) The park page says the park is closed Tue-Thu.
- City of Austin, Austin Water Walnut Creek Wastewater Treatment Plant receiving station (7113 East Martin Luther King Jr. Blvd. / FM 969): "The facility also
  accommodates sewage discharge from personally owned recreational vehicle (RV) sewage holding tanks. Rental RVs are not eligible." Hours documented from the same page.
Unknowns stay unknown: no RV dump fee is published on either page; Kickapoo hours/non-camper rules are not published for the dump station."""
from pathlib import Path
import json,hashlib,re
ROOT=Path(__file__).resolve().parents[1]; D='2026-12-09'
out=[]
sha=lambda p: hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
sp=lambda t: re.sub(r'\s+',' ',t)
M=f'Direct HTTPS request to the public official page on {D}; visible text frozen.'
# TPWD Kickapoo Cavern State Park
idx='https://tpwd.texas.gov/state-parks/parks-map'; pj='research/tpwd-parks-map-kickapoo-cavern-2026-12-09.json'
rec=json.loads((ROOT/pj).read_text())['record']; loc=rec['location']
assert rec['idname']=='kickapoo-cavern' and 'dump_station' in rec['amenities'] and rec['status']=='Open with alerts'
assert loc['address']=='20939 RR 674' and loc['zip']=='78832' and loc['city']=='Brackettville'
home='https://tpwd.texas.gov/state-parks/kickapoo-cavern'; ph='research/kickapoo-cavern-home-2026-12-09.txt'; t=sp((ROOT/ph).read_text())
hrs='Gate Hours : Friday - Sunday: 7 a.m. - 10 p.m. Monday: 7 a.m. - 4:30 p.m. Headquarters Hours: Friday - Monday: 8:30 a.m. - 4:30 p.m. Park Closed : Tuesday - Thursday.'; assert hrs in t
assert '20939 RR 674 Brackettville, TX 78832' in t
out.append({'id':'kickapoo-cavern','name':'Kickapoo Cavern State Park — RV dump station','property_name':'Kickapoo Cavern State Park','operator':'Texas Parks and Wildlife Department','source_type':'state_park_agency','state':'Texas','state_code':'TX','city':'Brackettville',
  'address':{'street':'20939 RR 674','city':'Brackettville','region':'TX','postal_code':'78832','country':'US','precision':'Park/property address, not the exact dump-station entrance.'},'last_checked':D,
  'verification_scope':'Official operator lists the dump-station amenity. Not an on-site inspection or confirmation that it is open today. One record per park, not per lane or physical outlet.',
  'park_status':rec['status'],'alerts':[{'text':'Screwworm Alert: New world screwworm has been found in parts of Texas. Check your pets and livestock often.','url':'https://tpwd.texas.gov/state-parks/park-information/notices/screwworm-alert'}],
  'source_url':idx,'operator_url':home,
  'sources':[{'url':idx,'type':'state_park_agency','supports':['dump_station','name','address','city','park_status'],'snapshot':pj,'sha256':sha(pj),'capture_method':f'Direct HTTPS request to the TPWD parks-map page on {D}; the embedded directory record for this park frozen as JSON.','evidence':f'TPWD public park-directory record idname=kickapoo-cavern captured {D}: amenities contains dump_station; status “Open with alerts”; address 20939 RR 674, Brackettville 78832. This verifies a listed facility, not live availability.'},
             {'url':home,'type':'state_park_agency','supports':['park_information'],'snapshot':ph,'sha256':sha(ph),'capture_method':M,'evidence':f'TPWD Kickapoo Cavern State Park page: “{hrs}” Entrance fee Adult $3 daily. The page does not mention the dump station, a dump fee or dump hours.','dump_mentions':[]}],
  'question_overrides':{}})
# City of Austin - Austin Water, Walnut Creek Wastewater Treatment Plant receiving station
u='https://www.austintexas.gov/water/liquid-waste-hauler-program'; p=f'research/austin-water-walnut-creek-receiving-station-{D}.txt'; t=sp((ROOT/p).read_text())
loc="The City's approved receiving station is located at the Walnut Creek Wastewater Treatment Plant, 7113 East Martin Luther King Jr. Blvd. (FM 969) ."; assert loc in t
rv='The facility also accommodates sewage discharge from personally owned recreational vehicle (RV) sewage holding tanks. Rental RVs are not eligible.'; assert rv in t
hrs='Hours: Monday–Friday: 6:30 a.m.–2:30 p.m. Saturday: 7 a.m.–2:45 p.m. Closed Sundays and City holidays'; assert hrs in t
hose='Discharging requires a 4-inch hose or 4-inch adapter.'; assert hose in t
out.append({'id':'austin-water-walnut-creek-receiving-station','property_name':'Walnut Creek Wastewater Treatment Plant receiving station (Austin Water, City of Austin)','name':'Walnut Creek Wastewater Treatment Plant (Austin Water) — RV sewage discharge','operator':'Austin Water (City of Austin)','source_type':'local_government','state':'Texas','state_code':'TX','city':'Austin',
  'address':{'street':'7113 East Martin Luther King Jr. Blvd. (FM 969)','city':'Austin','region':'TX','postal_code':None,'country':'US','precision':'Receiving-station address published by Austin Water (no ZIP given). The plant is under construction; follow posted traffic rules.'},'last_checked':D,
  'verification_scope':'Official Austin Water Liquid Waste Hauler Program page says the Walnut Creek receiving station accepts sewage discharge from personally owned RV holding tanks. Not an on-site inspection or confirmation that it is open today.',
  'park_status':'Operating status not confirmed; check operator','alerts':[{'text':'Austin Water traffic notice: ongoing construction at the Walnut Creek Wastewater Treatment Plant; do not exceed the posted 10 mph speed limit.','url':u}],'source_url':u,'operator_url':u,
  'sources':[{'url':u,'snapshot':p,'sha256':sha(p),'capture_method':M,'type':'local_government','supports':['dump_station','location','hours','non_guest_access'],'evidence':f'Austin Water Liquid Waste Hauler Program page: “{loc}” “{rv}” “{hrs}.” Special note: “{hose}” No RV dump fee is published on the page.'}],
  'question_overrides':{'hours':{'status':'documented','answer':'Monday–Friday 6:30 a.m.–2:30 p.m.; Saturday 7 a.m.–2:45 p.m.; closed Sundays and City holidays (Austin Water receiving-station hours).','source_url':u},
                        'non_guest_access':{'status':'documented','answer':'Accepts sewage from personally owned RV holding tanks; rental RVs are not eligible (Austin Water).','source_url':u}}})
(ROOT/f'research/additional-stations-{D}.json').write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
print('records',len(out))
