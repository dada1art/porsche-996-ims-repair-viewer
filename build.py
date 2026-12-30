import json
from pathlib import Path

S = {
"LN": ["LN Engineering bearing repair guide","https://docs.lnengineering.com/article/110-the-ims-bearing-retrofit-procedure"],
"KIT": ["LN Engineering replacement kit instructions","https://lnengineering.com/wp-content/uploads/2026/12/IMSR-Instruction-Warranty-2y-2026.pdf"],
"PEL": ["Pelican Parts clutch replacement guide","https://www.pelicanparts.com/techarticles/Porsche-996-997-Carrera/44-TRANS-Clutch_Replacement/44-TRANS-Clutch_Replacement.htm"],
"CH": ["2002 Carrera tightening specifications","https://charm.li/Porsche/2002/911%20Carrera%20Coupe%20%28996%29%20F6-3.6L/Repair%20and%20Diagnosis/Transmission%20and%20Drivetrain/Clutch/Specifications/Tightening%20Torques/"],
"RT": ["RennTech torque discussion for a 2003 Carrera","https://www.renntech.org/topic/32949-torque-specs-please/"],
"D6": ["Design911 pressure plate bolt listing","https://www.design911.com/p/flywheel-to-clutch-pressure-plate-bolt-porsche-996-boxster-cayman-997-90006713103/"],
"RL": ["Rennlist discussion of flywheel bolt counts","https://rennlist.com/forums/996-forum/237861-how-many-bolts-should-a-3-4l-flywheel-have.html"]
}

# id, view, step, name, qty, status, use, action, torque, note, sources
raw = [
("ppbolts","main",1,"Pressure plate bolts","6","replace","Hold the pressure plate to the flywheel.","Pelican Parts recommends using new bolts.", "23 Nm (17 ft-lb).","Loosen and tighten in several stages, moving between bolts on opposite sides.",["PEL","CH","D6"]),
("pressure","main",2,"Pressure plate","1","check","Presses the clutch disc against the flywheel.","Inspect it and replace it if worn. With a new clutch, LN Engineering recommends a new pressure plate, flywheel, and release bearing.","No separate tightening value.",["LN","PEL"]),
("disc","main",2,"Clutch disc","1","check","Connects the engine to the transmission when the clutch is engaged.","Replace it if worn. LN Engineering recommends replacing the pressure plate, flywheel, and release bearing when fitting a new clutch.","No separate tightening value.","Install the disc with a clutch alignment tool.",["LN","PEL"]),
("fwbolts","main",3,"Flywheel bolts","8","replace","Hold the flywheel to the crankshaft.","Always install new bolts. Pelican Parts says these bolts are designed to stretch once.","Sources disagree. All checked torque sources give 25 Nm first, then either an extra 90 degrees or an extra 120 degrees.","Check the final tightening angle for your specific car before doing the repair. The 2002 manual copy and LN are not the only sources involved: the 2002 copy gives 90 degrees, while a RennTech answer for a 2003 car gives 120 degrees. The bolt count comes from a forum discussion.",["PEL","CH","RT","RL"]),
("flywheel","main",4,"Dual-mass flywheel","1","check","Smooths the engine's rotation and holds the clutch.","Check whether the two halves move and spring back correctly. Replace the flywheel if it fails this check. Pelican Parts recommends replacing its pilot bearing and seal if the flywheel itself is reused.","No separate tightening value.",["LN","PEL"]),
("plugs","other",5,"Camshaft end plugs","4","replace","Close the openings used to lock the camshafts in position.","Install four new plugs.","Not verified.",["LN","KIT"]),
("tensioners","other",5,"Timing chain tensioners","3","check","Keep the timing chains tight.","Inspect them and replace worn tensioners or tensioners that made noise at startup. Put each tensioner back in its original location.","59 ft-lb (about 80 Nm), according to the LN Engineering kit instructions.","Lock the crankshaft and camshafts before removing tensioners. LN Engineering's general guide removes all three on this engine. Its kit instructions remove two first and remove the third if needed.",["LN","KIT"]),
("washers","other",5,"Tensioner sealing washers","1 per tensioner","replace","Seal the connection around each chain tensioner.","Use new washers when reinstalling the tensioners.","Tightened together with the tensioners.",["LN","KIT"]),
("rms","main",5,"Rear main seal","1","replace","Stops engine oil from leaking where the crankshaft exits the engine.","LN Engineering recommends replacing it with the updated seal, even if the old one is not leaking.","No tightening value.", "Use the correct installation tool to set the depth, and do not touch the inner lip with bare fingers. LN Engineering's two guides place this replacement at different points: the general guide does it before removing the bearing cover, and the kit instructions do it after installing the new bearing.",["LN","KIT"]),
("casebolts","other",5,"Rear engine case bolts","Not verified","check","Hold the rear of the engine case together.","The LN Engineering kit instructions say to replace the accessible bolts with new coated bolts. The general guide says to replace them if any have been leaking.","Not verified.","These bolts are drawn only to show the group. Their positions and number are not verified.",["LN","KIT"]),
("fb","main",6,"Bearing cover bolts","3","replace","Hold the intermediate shaft bearing cover to the engine.","Use three new coated bolts supplied with the new bearing.","10 Nm (7.5 ft-lb).","The original three M6 x 25 bolts can be used temporarily to pull the cover into place. Then remove them and install the new bolts.",["LN","KIT"]),
("nut","main",6,"Center nut","1","replace","Secures the bearing cover to the center of the intermediate shaft bearing.","Use the 12-point nut supplied with the replacement bearing.","10 Nm (7.5 ft-lb).","Apply sealant under the nut and liquid thread locker to the exposed threads after tightening.",["LN","KIT"]),
("flange","main",7,"Intermediate shaft bearing cover","1","check","Covers the intermediate shaft bearing and holds its seal.","Check the cover and its seals. The LN Engineering kit instructions describe installing a new cover, so check what your chosen kit includes.","No separate tightening value.","Do not force the cover on. The intermediate shaft must be centered.",["LN","KIT"]),
("fseal","main",7,"Bearing cover seal","1","check","Stops oil from leaking at the intermediate shaft bearing cover.","Lubricate the seal and replace it if it is damaged.","No tightening value.",["LN","KIT"]),
("snap","main",8,"Bearing retaining ring","1","keep","Holds the original single-row intermediate shaft bearing in place.","Keep the original ring if the replacement bearing uses it. Some replacement bearings use a different retaining ring.","No tightening value.",["LN","KIT"]),
("bearing","main",9,"Intermediate shaft bearing","1","replace","Supports the intermediate shaft, which helps drive the engine's timing chains.","Replace it when doing this preventive repair. If the bearing has already started to fail, stop.","No tightening value.","This demo covers the original single-row bearing in the 2002 to 2004 Carrera. If metal debris is found in the engine, LN Engineering says not to proceed with this replacement kit.",["LN","KIT"]),
("engine","main",0,"Engine case and shafts","","keep","Support the parts shown in this view.","Leave in place. This demo does not split the engine case.","Not applicable.",["LN"]),
]
parts=[]
for i,r in enumerate(raw):
 if len(r)==10:
  id,view,step,name,qty,status,use,action,torque,sources=r; note=""
 else:
  id,view,step,name,qty,status,use,action,torque,note,sources=r
 if id=="fwbolts":
  note="Check the final tightening angle for your specific car. The copied 2002 manual gives 90 degrees, while a RennTech answer about a 2003 car gives 120 degrees. The count of eight bolts comes from a forum discussion."
 if id=="pressure":
  torque, note = torque, "" 
 parts.append(dict(id=id,n=i+1,view=view,step=step,name=name,qty=qty,status=status,use=use,action=action,torque=torque,note=note,sources=sources))

Path("data.json").write_text(json.dumps(dict(parts=parts,sources=S),indent=2))

md=["# Porsche 996.2 Carrera M96.03, manual: IMS (intermediate shaft) bearing repair",
"Learning data for a preventive repair. Start after transmission removal. All model shapes and sizes are estimates.",
"Color parts orange for new/replace, yellow for check or kit-dependent, blue for keep. Show action, quantity, torque and sources on click.",
"Steps: 0 ready; 1 pressure plate bolts; 2 pressure plate and disc; 3 flywheel bolts; 4 flywheel; 5 lock crank and cams, remove timing parts, address rear main seal; 6 bearing cover bolts and nut; 7 cover and seal; 8 retaining ring; 9 IMS bearing.",
"Before starting: check cam timing and check oil for metal debris. [LN]"]
for p in parts:
 md.append(f'- {p["name"]}' + (f' (qty {p["qty"]})' if p["qty"] and p["qty"]!="Not verified" else "") + f' | step {p["step"]} | {p["status"].upper()} | {p["use"]} {p["action"]}' + (f' Torque: {p["torque"]}' if p["torque"] not in ["Not applicable","No separate tightening value","No tightening value","Tightened together with the tensioners."] else "") + (f' {p["note"]}' if p["note"] else "") + " [" + ",".join(p["sources"]) + "]")
md.append("Sources:")
for k,v in S.items():md.append(f"- {k}: {v[1]}")
markdown="\n".join(md)+"\n"
for phrase in ["Not applicable","No separate tightening value","No tightening value","Tightened together with the tensioners."]:
 markdown=markdown.replace(" Torque: "+phrase+".","")
Path("porsche-996-ims-repair.md").write_text(markdown)
t=Path("template.html").read_text()
three=Path(__file__).with_name("three.min.js").read_text()  # three.js library file, placed next to this script
t=t.replace("/*__THREE__*/",three.replace("</script>","<\\/script>"))
t=t.replace("__DATA__",json.dumps(dict(parts=parts,sources=S,markdown=markdown)).replace("</","<\\/"))
Path("porsche-996-ims-repair.html").write_text(t)
print(len(markdown.split()),len(markdown)//4)
