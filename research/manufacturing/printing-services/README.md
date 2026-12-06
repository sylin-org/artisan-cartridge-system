# ACS manufacturing service reconnaissance

Date: 2026-12-05. Research and budgetary estimates, not live quotes or a purchase order. No CAD was uploaded to vendors and no order placed. The S01-F01 geometry is not qualified for manufacture; use inert coupons before ordering a full functional shell.

## Suppliers
| Supplier | Best candidate use | Quote / evidence |
|---|---|---|
| JLC3DP | Budget SLA appearance samples, MJF/SLS nylon mechanical coupons, ASA/ABS FDM | https://jlc3dp.com/ ; https://jlc3dp.com/help/article/3d-printing-design-guideline |
| PCBWay | Comparative SLA and painted cosmetic samples, nylon | https://www.pcbway.com/rapid-prototyping/3d-printing/ ; https://www.pcbway.com/rapid-prototyping/3D-Printing/3D-Printing-SLA.html |
| Craftcloud | Compare landed prices across regional suppliers and processes | https://craftcloud3d.com/ |
| JawsTec | US MJF/SLS, black dye and vapor smoothing, inspection | https://app.jawstec.com/3d-print-quote/ ; https://www.jawstec.com/vapor-smoothing-services/ ; https://www.jawstec.com/nylon-3d-printing-service/ |
| Protolabs | US engineering benchmark, DFM and finishing | https://www.protolabs.com/services/3d-printing/multi-jet-fusion/ ; https://www.protolabs.com/services/3d-printing/finishing/ |
| Xometry | Additional engineering benchmark, request reviewed tolerance/flatness | https://www.xometry.com/manufacturing-standards/ |

JLC3DP lists starting prices of $0.30 SLA and $1 MJF/SLS/FDM, not applicable full-shell quotes. Its published August 2025 PA12 MJF rate was $0.275/g (https://jlc3dp.com/news/drastic-material-price-cuts-and-adjusted-post-processing-service-fees); use only as a historical planning anchor, not a verified current rate. July 2026 price changes include other materials and finishing (https://jlc3dp.com/news/materials-finishing-pricing-update-july2026). Independent June 2026 SLS comparative quote for one unrelated part varied from $44.51 to $303.96 among suppliers: https://all3dp.com/2/best-sls-3d-printing-services/ . A November 2026 third-party bracket example was $2.05 before shipping for 22.5 cm3 basic SLA resin, not painted or ACS geometry: https://3dprintpick.com/sla-3d-printing-service . Treat examples as market context, not transferable quotations.

## H1 preliminary cost model
S01-F01 build.py provides 220 x 220 mm roof, 220 x 238 mm floor, nominal 40 mm high side plates, 192 x 210 x 2 mm caddy proxy and 228 mm structural width hypothesis. Estimate mass from approximate geometric volumes with PA12 density about 1 g/cm3; no mesh measurement or slicer run. Include approximate rear closure and future hardware allowance. Endcaps must be hollowed/engineered rather than printing existing solid proxies as finished parts. Registration, docking, accessory rails and functional latches still require integration.

| Structural part group | Quantity | Assumed mass range g (group) | Cost using historical $0.275/g |
|---|---:|---:|---:|
| Roof | 1 | 155–170 | $43–47 |
| Floor | 1 | 185–200 | $51–55 |
| Side plates | 2 | 140–170 | $39–47 |
| Caddy | 1 | 75–90 | $21–25 |
| Rear closure, keys and future small mounts allowance | group | 25–60 | $7–17 |
| Total | | 580–690 | $160–190 rounded |

This excludes paint, finishing, packaging, shipping, duties/tax, electronics and actual fasteners/springs if needed. Build occupancy, minimums, geometry and current rates may dominate. Illustrative nonbinding budget ranges for economical outsourcing: mechanical coupon order $35–85; independent cosmetic front appearance kit $45–100; full basic FDM H1 prototype $80–160; mixed nylon structure and painted front H1 $200–350; premium finish and inspection H1 $300–500+. These are planning allowances, not supplier-specific quoted prices. Allow shipping/tax/import charges separately; obtain landed prices to the same destination. H2 and decorated colony are not estimated until geometry stabilizes.

## Manufacturing risks and requested finish
JLC PA12 MJF capacity 370 x 276 x 360 mm and typical tolerance ±0.3 mm up to 100 mm, ±0.4% above; at 220 mm this is ±0.88 mm for a nominal overall dimension, not a local rail-profile tolerance. https://jlc3dp.com/help/article/pa12-hp-nylon . Protolabs warns broad/thin parts above 7 inches can warp and recommends consistent approximately 3.175 mm walls: https://www.protolabs.com/services/3d-printing/multi-jet-fusion/ . Ask for explicit rail width, parallelism and flatness measurements, and finishing effects. Use process-specific clearance coupons (e.g. 0.20, 0.35, 0.50, 0.65 mm per-side profile offset; proposed, not frozen) and full-length witness rails before full enclosure. Do not compensate for poor flatness solely by making rails loose.

For cosmetics, compare sanded/painted SLA and vapor-smoothed/dyed PA12. JLC offers Pantone C/U color choices and selective painting but explicitly describes its spray process as non-industrial-grade: https://jlc3dp.com/help/article/questions-about-jlc3dp-spray-painting . PCBWay advertises matte and gloss painting. Protolabs advertises black dyed MJF and vapor smoothing. Ask for finish swatches, target color/gloss, A-side cosmetic face, hidden support marks, no coating on mating rails, and dimensions after finish. Resin appearance samples are not structural/thermal qualification. JLC 9600 resin HDT 59 C at 0.45 MPa: https://jlc3dp.com/help/article/photosensitive-9600-resin . PA12 properties depend on process and load; HDT is not continuous service temperature. Require material datasheets and applicable flammability/creep evidence before powered product use.

## Procurement sequence
1. Compare the same short mechanical coupon files in MJF PA12 and FDM ASA, plus an external key coupon, with multiple clearances; preserve process and build orientation.
2. Separately print a small lozenge endcap and fascia section in painted SLA or finished nylon for appearance, with an unpainted rail witness. No live electronics or load-bearing use for cosmetic prototypes.
3. After local fit and full-length straightness tests, quote identical revised H1 files with JLC3DP, PCBWay, Craftcloud, JawsTec and optionally Protolabs/Xometry. Compare total delivered cost, material, finish, dimensional inspection, turnaround and reprint policy. Do not upload unapproved drafts as manufacturing orders.
4. Only then commission the full inert reference shell and perform mechanical/thermal qualification before powered use. No purchases authorized or performed.
