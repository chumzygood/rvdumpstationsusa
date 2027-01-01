"""Jan 1 2027: first Oklahoma properties, all U.S. Army Corps of Engineers campgrounds whose
Recreation.gov facility records (captured by direct HTTPS request on 2027-01-01) list a dump station.
Also adds supplemental official evidence to previously unknown questions at existing Texas properties.
Unknowns stay unknown."""
from pathlib import Path
import json,hashlib,re,html
ROOT=Path(__file__).resolve().parents[1]; D='2027-01-01'
def clean(t): return ' '.join(re.sub(r'<[^>]+>',' ',html.unescape(str(t or ''))).split())
def sha(p): return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def recgov(eid):
 p=f'research/recgov-{eid}-{D}.json'
 c=json.loads((ROOT/p).read_text())['campground']
 assert str(c['facility_id'])==eid and c['org_code']=='USACE'
 texts=list((c.get('facility_description_map') or {}).values())+[c.get('facility_directions') or '']+[n.get('notice_text','') for n in c.get('notices') or [] if n.get('active',True)]
 return p,c,' '.join(clean(t) for t in texts)
def rg(eid,p,ev,supports):
 return {'url':f'https://www.recreation.gov/camping/campgrounds/{eid}','snapshot':p,'sha256':sha(p),'capture_method':f'Direct HTTPS request to the public Recreation.gov campground record (api/camps/campgrounds/{eid}) on {D}.','type':'federal_usace','supports':supports,'evidence':ev}

# eid, id, property, lake/area, dump evidence, state evidence, questions, alerts
SPEC=[
 ('233429','usace-ok-fortgibson-blue-bill-point','Blue Bill Point Campground','Fort Gibson Lake',
  'Amenities include flush and pit toilets, drinking water, showers, a dump station, playground, concrete cornhole pitch, 2 boat ramps and courtesy dock.',
  'Blue Bill Point is located on the banks of Flat Rock Bay on tranquil Fort Gibson Lake in northeastern Oklahoma.',
  {'seasonal':('This campground is open year-round','campground season; a separate dump-station season is not stated')},
  ['Park gates are locked from 10 p.m. until 6 a.m. during peak season (April 1 - Sep. 30).']),
 ('10119481','usace-ok-chouteau-afton-landing','Afton Landing Campground','Arkansas River - Chouteau Lock and Dam',
  'Amenities offered are vault toilet, drinking water, dump station, playground, boat ramp and courtesy dock.',
  'approximately 6 miles west of Wagoner, OK.',
  {'seasonal':('Campsites are only available March - October.','campsite season; a separate dump-station season is not stated')},
  ['Campsites are only available March - October.']),
 ('233436','usace-ok-eufaula-brooken-cove','Brooken Cove Campground','Eufaula Lake',
  'Turn around for dump station is limited for larger RVs, you may need to utliize the loop around the Sports Complex to approach from the correct direction for your rig.',
  'From Enterprise, Oklahoma, take Highway 71 north',
  {'big_rig_access':('Turn around for dump station is limited for larger RVs, you may need to utliize the loop around the Sports Complex to approach from the correct direction for your rig.','')},
  ['Gates open at 6AM and close at 10PM','Turn around for dump station is limited for larger RVs, you may need to utliize the loop around the Sports Complex to approach from the correct direction for your rig.']),
 ('233444','usace-ok-texoma-buncombe-creek','Buncombe Creek Campground','Lake Texoma',
  'Two boat ramps, a dock and dump station are located on-site.',
  'From Madill, OK, travel south on Highway 99',
  {'seasonal':('Park Closes during the off season months from December 1 to March 31.','park season; a separate dump-station season is not stated')},
  ['Park Closes during the off season months from December 1 to March 31.','Entrance gates are open from 6 a.m.-10 p.m.']),
 ('233447','usace-ok-canton-canadian','Canadian Campground','Canton Lake',
  'Amenities include flush and pit toilets, showers, drinking water, 2 dump stations, three boat ramps and a playground.',
  'From Canton, OK:',
  {},
  ['From November - March, electricity will remain on and water will be off and only pit toilet restroom facilities will be available.']),
 ('233448','usace-ok-texoma-caney-creek','Caney Creek Campground','Lake Texoma',
  'A boat ramp, dock, small playground and dump station are located on-site.',
  'From Hwy 32 in Kingston, OK, take Donahoo Road south.',
  {'seasonal':('Some sites in Caney will be closed during the off season, pay boat launch fee at vault located at the front of the park. Park will be fully open starting April 1st.','park season; a separate dump-station season is not stated')},
  ['Some sites in Caney will be closed during the off season, pay boat launch fee at vault located at the front of the park. Park will be fully open starting April 1st.','Entrance gates are open from 6 a.m.-10 p.m.']),
 ('233457','usace-ok-tenkiller-chicken-creek','Chicken Creek Campground','Tenkiller Ferry Lake',
  'The park has flush toilets, hot showers, water hydrants, a swim beach, playground, dump station and a boat ramp complex.',
  'From Gore, Oklahoma, go 17.5 miles northeast on Highway 100',
  {},
  ['Quiet hours: 10:00 pm - 6:00 am. Entrance gate will be closed during this time.']),
 ('233464','usace-ok-tenkiller-cookson-bend','Cookson Bend Campground','Tenkiller Ferry Lake',
  'The park has waterborne restrooms with hot showers, drinking water, a dump station, swim beach, playground, and boat ramps.',
  'From Tahlequah, OK go 17.5 miles southeast on Highway 82.',
  {},
  ['Quiet hours: 10:00 pm - 6:00 am. Entrance gate will be closed during this time.']),
]
out=[]
for eid,id,name,lake,ev,stateev,qs,alerts in SPEC:
 p,c,t=recgov(eid)
 assert ev in t,(eid,ev)
 assert stateev in t,(eid,stateev)
 lake_key=lake.split(' ')[0] if lake!='Lake Texoma' else 'TEXOMA'
 parent=clean(c.get('alternate_names'))+' '+t
 assert lake_key.lower().replace('','') in parent.lower() or lake_key.lower() in json.dumps(c).lower(),(eid,lake_key)
 url=f'https://www.recreation.gov/camping/campgrounds/{eid}'
 prop=f'{name} — {lake}'
 area=lake+' area'
 address={'street':None,'city':area,'region':'OK','postal_code':None,'country':'US','precision':'Street address not confirmed as the campground address (office, mailing, shared or conflicting addresses are not used). This is a named-area listing, not a precise-entrance claim; follow the official operator directions.'}
 city=area
 if eid=='233429':
  a='Address for GPS: Blue Bill Point Campground, 67260 S. 307 Rd., Wagoner, Oklahoma 74467.'
  assert a in t
  city='Wagoner'
  address={'street':'67260 S. 307 Rd.','city':'Wagoner','region':'OK','postal_code':'74467','country':'US','precision':f'Campground address published on Recreation.gov: “{a}” This is the property address, not the exact dump-station entrance.'}
 overrides={}
 for k,(q,note) in qs.items():
  assert q in t,(eid,q)
  overrides[k]={'status':'documented','answer':'Recreation.gov: “'+q+'”'+(f' ({note}).' if note else ''),'source_url':url}
 al=[]
 for q in alerts:
  assert q in t,(eid,q)
  suffix=' (gate hours, not confirmed dump-station hours).' if re.search('gate',q,re.I) and not re.search('dump',q,re.I) else ''
  al.append({'text':'Recreation.gov: “'+q+'”'+suffix,'url':url})
 directions=clean(c.get('facility_directions'))
 evidence=f'Recreation.gov facility record for {c["facility_name"].strip()}: “{ev}” Location: “{stateev}”'
 if directions and stateev not in directions:
  evidence+=f' Directions: “{directions}”'
 elif directions and directions!=stateev:
  evidence+=f' Directions: “{directions}”'
 out.append({'id':id,'property_name':prop,'name':prop+' — RV dump station','operator':'U.S. Army Corps of Engineers','source_type':'federal_usace','state':'Oklahoma','state_code':'OK','city':city,
  'address':address,'last_checked':D,'verification_scope':'The federal reservation system (Recreation.gov) lists a dump station for this campground. Not an on-site inspection or confirmation that it is open today. One record per property, not per lane or physical outlet.',
  'park_status':'Operating status not confirmed; check operator','alerts':al,'source_url':url,'operator_url':url,
  'sources':[rg(eid,p,evidence,['dump_station','location']+list(overrides))],
  **({'question_overrides':overrides} if overrides else {})})
(ROOT/f'research/additional-stations-{D}.json').write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')

updates=[]
for sid,eid,q in [
 ('usace-belton-cedar-ridge-park','232546','The park offers 2 RV dump stations (W/ Non-Potable water).'),
 ('usace-belton-live-oak-ridge-park','232626','1 Dump Station w/ Non-Potable Water'),
 ('usace-belton-white-flint-park','234199','The park offers 1 RV dump station (W/ Non-Potable water).')]:
 p,c,t=recgov(eid);assert q in t,(eid,q)
 url=f'https://www.recreation.gov/camping/campgrounds/{eid}'
 updates.append({'id':sid,'source':rg(eid,p,f'Recreation.gov facility record for {c["facility_name"].strip()} (checked {D}): “{q}”',['potable_water']),
  'questions':{'potable_water':{'status':'documented','answer':f'The dump station has non-potable water. Recreation.gov (checked {D}): “{q}”','source_url':url}}})
lp=f'research/usace-lavon-fees-{D}.txt';lt=' '.join((ROOT/lp).read_text().split())
assert 'Use Fee Dump Station Fee $5.00 Free' in lt
lu='https://www.swf-wc.usace.army.mil/lavon/Recreation/Fees.shtml'
ltext='USACE Lavon Lake fees table (checked '+D+') lists “Dump Station Fee” as a use fee: $5.00 in the “Nightly Rate” column and “Free” in the “With Discount” column. This is the lake-wide fee table; confirm the applicable charge and discount eligibility with the operator.'
updates.append({'id':'usace-lavon-east-fork','source':{'url':lu,'snapshot':lp,'sha256':sha(lp),'capture_method':f'Direct HTTPS request to the public official page on {D}; visible text frozen.','type':'federal_usace','supports':['fee'],'evidence':ltext},
 'questions':{'fee':{'status':'documented','answer':ltext,'source_url':lu}}})
(ROOT/f'research/question-updates-{D}.json').write_text(json.dumps(updates,indent=2,ensure_ascii=False)+'\n')
print('records',len(out),'updates',len(updates))
