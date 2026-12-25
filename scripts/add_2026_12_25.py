"""Dec 25 2026: five Texas local-government properties whose official city/county pages state a dump station, captured by direct HTTPS
request on 2026-12-25 and frozen as research/<id>-2026-12-25.txt (+ sha256; Lake Jacksonville source is the City's campgrounds-map PDF, also kept as PDF):
- Hemphill County Recreation Park (Hemphill County; North 6th Street across from the Rodeo Grounds, Canadian): "There are 26 RV slots available with
  water, electricity and a sewage dump on site." Lake Marvin (the County's second area) "only has water and electricity available" and is not added.
- Lake Jacksonville Campgrounds (City of Jacksonville; Lake Jacksonville 2703 Byrd Road): "a RV sewer dump station by the park entrance."
- Eddleman Park (City of Graham; 130 Boat Ramp Road, Graham, Texas 76450): "No Direct Sewer Hook-ups - Sewer Dump Station Available".
- Ballinger City Park (City of Ballinger; 120 Crosson Ave.): "A public RV dump station is located on the left side when exiting the park toward Park Street."
- Ballinger Municipal Lake RV Sites (City of Ballinger; about 4 miles west of town near FM 2111 and County Road 289): "a dump station is available near the
  restrooms." Seasonal notice: RV area closed December 1 to March 1 (documented as seasonal answer).
Ballinger's parks page was listed as "no dump station named" on Dec 14; the page checked today does name dump stations at both properties.
Not added: City of Lamesa RV Parking Area (still no location published); Lake Sweetwater (dump mention only on a private site, lakesweetwater.com);
Seymour "The RV Spot" and Brownwood Riverside Park RV (sewer hookups only, no dump station named); Cuero Municipal Park, Brenham parks, Childress Fair Park,
Hamilton parks, Bastrop County parks, BRA Possum Kingdom parks, KOA Lubbock/Austin East/Dallas-Arlington pages (no dump mention); USACE Fort Worth District
Corps-park pages rescanned (dump-station mentions all belong to already listed parks); 162 Texas county websites scanned (only Hemphill names a dump).
Unknowns stay unknown: dump fee, potable water, non-guest access, dump hours, payment, big-rig access."""
from pathlib import Path
import json,hashlib,re
ROOT=Path(__file__).resolve().parents[1]; D='2026-12-25'
sp=lambda t: re.sub(r'\s+',' ',t)
def load(p): return sp((ROOT/p).read_text())
def src(url,p,ev,supports,method=None):
  sha=hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
  return {'url':url,'snapshot':p,'sha256':sha,'capture_method':method or f'Direct HTTPS request to the public official page on {D}; visible text frozen.','type':'local_government','supports':supports,'evidence':ev}
def rec(id,prop,operator,city,address,scope,url,sources,overrides=None,suffix='RV dump station'):
  r={'id':id,'property_name':prop,'name':f'{prop} — {suffix}','operator':operator,'source_type':'local_government','state':'Texas','state_code':'TX','city':city,
     'address':address,'last_checked':D,'verification_scope':scope,'park_status':'Operating status not confirmed; check operator','alerts':[],
     'source_url':url,'operator_url':url,'sources':sources}
  if overrides: r['question_overrides']=overrides
  return r

# Hemphill County
uh='https://www.co.hemphill.tx.us/page/hemphill.parks.rec'; ph=f'research/hemphill-county-recreation-park-{D}.txt'; th=load(ph)
h1='The main area is the Hemphill County Recreation Park. This park is located on North 6th Street across from the Rodeo Grounds.'; assert h1 in th
h2='There are 26 RV slots available with water, electricity and a sewage dump on site.'; assert h2 in th
h3='The cost is $20 per night with a maximum stay of 5 nights.'; assert h3 in th
h4='This site has a few camping and RV areas, but only has water and electricity available.'; assert h4 in th
h5="you may contact the County Judge's Office at 806-323-6521."; assert h5 in th

# Lake Jacksonville
uj='https://jacksonvilletx.org/DocumentCenter/View/117/Lake-Jacksonville-Campgrounds-Map-PDF'; pj=f'research/lake-jacksonville-campgrounds-map-{D}.txt'; tj=load(pj)
j1='a RV sewer dump station by the park entrance.'; assert j1 in tj
j2='2703 Byrd Road'; assert j2 in tj
j3='The City of Jacksonville maintains the Lake Jacksonvile Recreational area'; assert j3 in tj
j4='For Reservations, Contact Us Monday-Friday 8 a.m. – 4 p.m. at (903) 625-5626'; assert j4 in tj

# Graham
ug='https://www.cityofgrahamtexas.com/parks/'; pg=f'research/graham-eddleman-park-{D}.txt'; tg=load(pg)
g1='Eddleman Park – Overnight Camping-10 Tent Spaces, 12 RV Spaces, Electric/Water Hook-ups, No Direct Sewer Hook-ups – Sewer Dump Station Available Located: 130 Boat Ramp Road, Graham, Texas 76450'; assert g1 in tg
g2='Camping Cost $20.00/day or $120.00/week.'; assert g2 in tg
g3='For park questions, please call 940.549.3322 or 940.549.3323.'; assert g3 in tg

# Ballinger
ub='https://www.baltx.org/parks-and-recreation'; pb=f'research/ballinger-parks-and-recreation-{D}.txt'; tb=load(pb)
b1='Ballinger has a 20-acre city park located on the banks of Elm Creek at 120 Crosson Ave.'; assert b1 in tb
b2='The Ballinger City Park offers convenient RV connections and facilities for $20 per day.'; assert b2 in tb
b3='A public RV dump station is located on the left side when exiting the park toward Park Street.'; assert b3 in tb
b4='Ballinger Lake is located about 4 miles west of town near the intersection of FM 2111 and County Road 289.'; assert b4 in tb
b5='All campsites include water, and a dump station is available near the restrooms.'; assert b5 in tb
b6='Seasonal Notice: The RV area at Ballinger Municipal Lake is closed from December 1 to March 1 each year due to cold weather.'; assert b6 in tb
b7='Please call City Hall at 325-365-3511 for availability.'; assert b7 in tb

out=[
 rec('hemphill-county-recreation-park','Hemphill County Recreation Park (Hemphill County)','Hemphill County','Canadian',
  {'street':None,'city':'Canadian','region':'TX','postal_code':None,'country':'US','precision':'The County page says only that the park “is located on North 6th Street across from the Rodeo Grounds” (no street number or ZIP). County Judge\'s Office 806-323-6521.'},
  'Official Hemphill County Parks and Recreation page says the Recreation Park has “a sewage dump on site.” Not an on-site inspection or confirmation that it is open today. One record per property.',
  uh,[src(uh,ph,f'Hemphill County Parks and Recreation page: “{h1}” “{h2}” “{h3}” (camping cost, not a dump fee). The County\'s second area, Lake Marvin, “{h4}” County Judge\'s Office 806-323-6521. No dump fee, dump hours or non-camper rule is published.','dump_station location'.split())]),
 rec('jacksonville-lake-jacksonville-campgrounds','Lake Jacksonville Campgrounds (City of Jacksonville)','City of Jacksonville Parks and Recreation','Jacksonville',
  {'street':'2703 Byrd Road','city':'Jacksonville','region':'TX','postal_code':None,'country':'US','precision':'Address printed on the City of Jacksonville “Lake Jacksonville Campgrounds” map (“2703 Byrd Road”, printed under the “Lake Jacksonville” title); ZIP not published there. The map says the dump station is “by the park entrance.” Reservations (Mon–Fri 8 a.m.–4 p.m.) (903) 625-5626.'},
  'Official City of Jacksonville Lake Jacksonville Campgrounds map says the camping area has “a RV sewer dump station by the park entrance.” Not an on-site inspection or confirmation that it is open today. One record per property.',
  uj,[src(uj,pj,f'City of Jacksonville “Lake Jacksonville Campgrounds” map (PDF on jacksonvilletx.org): “{j3}” … “The camping area also has restroom facilities with showers for the campers and {j1}” Address on the map: “{j2}” (printed beneath the “Lake Jacksonville” title). “{j4}”. Nightly camping prices are listed; no dump fee, dump hours or non-camper rule is published.',['dump_station','location'],f'Direct HTTPS request to the public official City of Jacksonville PDF on {D}; text extracted with pdftotext and frozen (PDF kept alongside).')],
  suffix='RV sewer dump station'),
 rec('graham-eddleman-park','Eddleman Park (City of Graham)','City of Graham Parks','Graham',
  {'street':'130 Boat Ramp Road','city':'Graham','region':'TX','postal_code':'76450','country':'US','precision':'Park address published on the City of Graham Parks page (“Located: 130 Boat Ramp Road, Graham, Texas 76450”). Parks questions 940.549.3322 or 940.549.3323.'},
  'Official City of Graham Parks page lists “Sewer Dump Station Available” for Eddleman Park. Not an on-site inspection or confirmation that it is open today. One record per property.',
  ug,[src(ug,pg,f'City of Graham Parks page, Parks and Amenities: “{g1}” “{g2}” (camping cost, not a dump fee). “{g3}” No dump fee, dump hours or non-camper rule is published.',['dump_station','location'])]),
 rec('ballinger-city-park','Ballinger City Park (City of Ballinger)','City of Ballinger','Ballinger',
  {'street':'120 Crosson Ave.','city':'Ballinger','region':'TX','postal_code':None,'country':'US','precision':'Park address published on the City of Ballinger Parks and Recreation page (“located on the banks of Elm Creek at 120 Crosson Ave.”); ZIP not published there. The dump station is “on the left side when exiting the park toward Park Street.” City Hall 325-365-3511.'},
  'Official City of Ballinger Parks and Recreation page says “A public RV dump station” is in Ballinger City Park. Not an on-site inspection or confirmation that it is open today. One record per property.',
  ub,[src(ub,pb,f'City of Ballinger Parks and Recreation page: “{b1}” “{b2}” (RV site rate, not a dump fee). “{b3}” No dump fee, dump hours or non-camper rule is published.',['dump_station','location'])]),
 rec('ballinger-municipal-lake','Ballinger Municipal Lake RV Sites (City of Ballinger)','City of Ballinger','Ballinger',
  {'street':None,'city':'Ballinger','region':'TX','postal_code':None,'country':'US','precision':'No street address published; the City page says “Ballinger Lake is located about 4 miles west of town near the intersection of FM 2111 and County Road 289.” The dump station is “near the restrooms.” City Hall 325-365-3511.'},
  'Official City of Ballinger Parks and Recreation page says “a dump station is available near the restrooms” at the Ballinger Municipal Lake RV sites. Not an on-site inspection or confirmation that it is open today. One record per property.',
  ub,[src(ub,pb,f'City of Ballinger Parks and Recreation page, Ballinger Municipal Lake RV Sites: “{b4}” “{b5}” “{b6}” “{b7}” No dump fee, dump hours or non-camper rule is published.',['dump_station','location','seasonal'])],
  overrides={'seasonal':{'status':'documented','answer':'City of Ballinger: “The RV area at Ballinger Municipal Lake is closed from December 1 to March 1 each year due to cold weather.” (RV-area closure; a separate dump-station season is not stated).','source_url':ub}}),
]
(ROOT/f'research/additional-stations-{D}.json').write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
print('records',len(out))
