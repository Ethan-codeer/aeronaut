# Airbus A320neo geometry and paint review

The model represents a CFM LEAP-1A-powered A320neo with Airbus Sharklets, paired overwing exits, and a 37.57 m fuselage. The Airbus Type Certificate Data Sheet identifies the A320-251N as a LEAP-1A variant and the A320-271N as a Pratt & Whitney-powered variant. [EASA.A.064, Airbus A318, A319, A320 and A321](https://www.easa.europa.eu/en/document-library/type-certificates/easaa064-airbus-a318-a319-a320-a321)

## Engine station

Coordinates use metres with +Y forward, +X starboard and +Z up. Airbus gives a 5.75 m offset from centreline and an inlet at 11.14 m aft of the nose. The original local positions already match those dimensions. [Airbus Aircraft Characteristics, July 2026, general dimensions figure 2-2-0-991-009-A01, sheet 2, PDF page 49](https://mediaassets.airbus.com/pm_38_916_916266-iujedqawwy.pdf?fileName=aca32001-jul-2026-2.pdf#page=49)

| Station | Previous centre `(X, Y, Z)` | V1.4.1 centre `(X, Y, Z)` | Aft of nose |
| --- | --- | --- | --- |
| Port LEAP-1A | (−5.750, +7.645, −2.040) | (−5.750, +7.645, −1.950) | 11.14 m |
| Starboard LEAP-1A | (+5.750, +7.645, −2.040) | (+5.750, +7.645, −1.950) | 11.14 m |

The front view places the inlet centre approximately 1.95 m below the midpoint of the barrel. The ground-clearance table gives 0.46 m and 0.47 m at the two maximum-ramp-weight centre-of-gravity conditions and 0.56 m at the maintenance empty weight. Raising both centres by 0.09 m moves the model cowl’s lowest point from about 0.41 m to 0.50 m above its neutral ground plane. This is a parked-attitude approximation. The 4.22 m nacelle length and 1.326 m nominal radius are retained scale estimates. The shared generator derives the pylon and duct from the same station. [Airbus general dimensions, sheet 1, PDF page 48](https://mediaassets.airbus.com/pm_38_916_916266-iujedqawwy.pdf?fileName=aca32001-jul-2026-2.pdf#page=48) · [Airbus ground clearances, PDF page 57](https://mediaassets.airbus.com/pm_38_916_916266-iujedqawwy.pdf?fileName=aca32001-jul-2026-2.pdf#page=57)

## Flight deck glazing

The manufacturer front and side drawings show three panes per side. The forward panes meet at a narrow centre post. Each middle side pane has a slanted forward edge and a taller aft edge. The outer pane has the near-vertical shared post and clipped aft corners visible in profile. G-UZHU provides independent, subtype-matched photographic evidence of the lower outer corners, the posts and the colour around the panes. The model uses six individually mapped surfaces and retains the separate visible gaps. This airframe has no model-wide painted windshield mask. [Airbus front and side drawings, PDF page 48](https://mediaassets.airbus.com/pm_38_916_916266-iujedqawwy.pdf?fileName=aca32001-jul-2026-2.pdf#page=48) · [Alan Wilson, G-UZHU, April 2026](https://commons.wikimedia.org/wiki/File:Airbus_A320-251N_G-UZHU_easyJet.jpg) · [Anna Zvereva, G-UZHU, December 2019](https://commons.wikimedia.org/wiki/File:EasyJet,_G-UZHU,_Airbus_A320-251N_(49586042722).jpg)

The former generic cockpit spanned nose distances 1.38–3.06 m. The new individual contours span 1.37–3.29 m and use 16–89° above the starboard horizontal. The coordinates fit the existing shell to scaled drawing features and photo observations. Perspective, the simplified shell and the published drawing resolution limit dimensional precision. All fuselage stations are retained. [Geometry module](../../../scripts/digital-hangar/aircraft/a320neo.py)

## Livery review

| Candidate | Evidence and decision |
| --- | --- |
| easyJet | Cleared for the editorial atlas. easyJet specifies LEAP-1A engines and Sharklets. Dated A320-251N photos show the orange sweep, titles, full orange fin, engine cowl and outboard winglet. The atlas follows the exported cabin-window line and fin outline, paints both nacelle islands, and independently orients the four wordmarks. The Commons text-only record covers the Cooper Black letter outlines. easyJet’s trademark rights remain applicable. [Fleet](https://www.easyjet.com/en/help/boarding-and-flying/our-fleet) · [Appearance, 2019](https://commons.wikimedia.org/wiki/File:EasyJet_A320neo_(G-UZHU)_@_MAN,_July_2019.jpg) · [Appearance, 2026](https://commons.wikimedia.org/wiki/File:Airbus_A320-251N_G-UZHU_easyJet.jpg) · [Wordmark rights](https://commons.wikimedia.org/wiki/File:EasyJet_logo.svg) |
| Lufthansa | Pending aircraft match. The examined 2018-scheme aircraft D-AIJE is an A320-271N with Pratt & Whitney engines. Its exterior paint evidence and public-domain logo record are available for a matching airframe review. [Fleet](https://www.lufthansa.com/us/en/32n) · [D-AIJE subtype](https://commons.wikimedia.org/wiki/Category:D-AIJE_(aircraft)) · [Appearance](https://commons.wikimedia.org/wiki/File:D-AIJE.jpg) · [Logo record](https://commons.wikimedia.org/wiki/File:Lufthansa_Logo_2018.svg) |
| IndiGo | Matching LEAP-1A aircraft VT-IID and VT-IPG show the blue and white fleet paint. Redistribution clearance for its identity artwork is pending. [VT-IID subtype](https://commons.wikimedia.org/wiki/Category:VT-IID_(aircraft)) · [Appearance](https://commons.wikimedia.org/wiki/File:IndiGo,_VT-IID,_Airbus_A320-251N_(52016100111).jpg) · [Identity rights record](https://en.wikipedia.org/wiki/File:IndiGo.svg) |
| China Eastern | Matching A320-251N aircraft B-1033, B-301Z and B-300R establish the variant and standard scheme. Redistribution clearance for the swallow device is pending. [B-1033 subtype](https://commons.wikimedia.org/wiki/Category:B-1033_(aircraft)) · [Appearance](https://commons.wikimedia.org/wiki/File:CHINA_EASTERN_AIRLINES_A320-251N_B-300R_HND_RJTT_28-JUN-2023_(53442146585).jpg) · [Identity rights record](https://en.wikipedia.org/wiki/File:China_Eastern_Airlines_logo.svg) |
