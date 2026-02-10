from thermal_eye.core import ThermalAnalyzer
t=ThermalAnalyzer()
for temp in [20,36.6,38.5,95,50]:
    r=t.classify_heat_source(temp)
    print(f"{temp}C -> {r['source']} ({r['confidence']})")
hm=t.generate_heatmap(80,60)
print(f"\nHeatmap: {hm['width']}x{hm['height']}, {len(hm['hot_spots'])} hot spots")
