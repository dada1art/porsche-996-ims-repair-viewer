# Porsche 996 IMS repair viewer

An interactive 3D view of the intermediate shaft (IMS) bearing repair on a 2002 to 2004 Porsche 996.2 Carrera with a manual transmission. It is a visual learning aid that shows the parts in removal order, like an exploded view in a repair manual.

![Preview of the viewer](preview.png)

## What you can do
- Separate the parts with the slider, from assembled to expanded.
- Step through the repair with "Remove next parts".
- Click a part to see its name, what it does, whether to replace, check or keep it, the quantity, and the tightening value (torque), with sources.
- Switch between the clutch, flywheel and bearing view and the timing parts and end case bolts view.

## Note on accuracy
The 3D shapes, sizes and positions are simplified estimates made for learning. They are not factory drawings and not a complete repair procedure. Some torque values differ between sources, and the viewer says so where that happens. Always check the repair information for your specific car.

## Open it
Open `porsche-996-ims-repair.html` in a web browser. It is one file and works offline.

`porsche-996-ims-repair.md` has the same part data in short form. `data.json` holds the part data used to build the page.

## Rebuild (optional)
`build.py` builds the HTML file from `template.html` and `data.json`. It needs the three.js library saved as `three.min.js` next to the script.

## Sources
The sources for each part are listed in `porsche-996-ims-repair.md` and shown in the viewer.
