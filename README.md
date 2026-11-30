# CF-560 | Comparative screening LCA and eco-design
Independent educational case study. No measured performance or verified LCI database used. Open index.html locally or deploy all files to GitHub Pages. Run `python analysis.py` with Python 3 (standard library only) to regenerate metrics.json; run `python build_dashboard.py` to embed updated data in the dashboard.

## Goal and scope
Compare complete fan assemblies delivering 2 m³/s at 1,000 Pa for 90,000 hours over 15 years. Reference fan 60% aerodynamic / 90% motor efficiency; eco fan 72% / 92%. Equivalent service and life assumed; not demonstrated. Project 03 supplies the 560 mm impeller concept (19.34 kg); housing, motor and other materials are newly assumed. No replacement of whole fans. Capital equipment and infrastructure excluded; servicing travel and lubricants excluded. Road freight aggregate includes inbound, distribution and end-of-life trips. Packaging is separately modelled. Factory electricity includes manufacturing operations. Steel inputs include 9 kg of recovered offcuts in each scenario; remaining product mass 62 / 60 kg. Replacement parts assumed discarded at servicing, modelled in end-of-life stage. Simplified cut-off approach: recycled input bears its assumed supply burden; outgoing recovery treatment bears a burden, no avoided virgin production credit. No double-counting of credits.

## Inventory and impact calculation
Each activity multiplied by a factor in factors.csv. Units: climate kg CO2e, acidification kg SO2-equivalent (illustrative convention), water m³ freshwater consumption. These are synthetic aggregate impact factors, not actual elementary-flow LCIA or validated database results; no claim of ISO or PEF compliance. Grid scenario control varies use-phase climate factor only, not factory electricity or other indicators. The electricity factor is assumed constant over the lifetime. All comparisons are conditional on the assumptions. The two additional impact categories are educational screening indicators, not a comprehensive environmental assessment.

## Uncertainty
5,000 paired Monte Carlo draws, seed 42. Shared triangular grid intensity (0.02, mode 0.05, 0.20 kg/kWh), common service hours (60k, 90k, 100k), shared factor multipliers (0.8, 1, 1.2) for non-use factors; independent fan efficiencies baseline (0.56, 0.60, 0.64), eco (0.65, 0.72, 0.76); motor efficiencies fixed. Percentiles represent assumed scenario uncertainty, not statistical confidence or empirical probability. Efficiency ranges intentionally do not overlap; this biases the simulated probability of benefit. Each paired draw provides equal service to both scenarios.

## Eco-design and validation
Prioritise aerodynamic optimisation, high-efficiency motor, recycled steel procurement, modular bearing/motor interfaces, replaceable wear parts and reversible fasteners. Validate fan curves, service life, noise, strength, repair time and supplier-specific material datasets before making comparative public claims. Assess other environmental categories and independent critical review as applicable. Circularity metrics are design proxies only.

## References (methodology only, not numerical factors)
- ISO 14040: https://www.iso.org/standard/37456.html
- ISO 14044: https://www.iso.org/standard/38498.html
- EU PEF method: https://green-forum.ec.europa.eu/green-business/environmental-footprint-methods/pef-method_en
