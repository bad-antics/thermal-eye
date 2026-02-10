"""Thermal Imaging Analysis"""
import json,random,math

class ThermalAnalyzer:
    BODY_TEMPS={"human":{"min":35.5,"max":37.5,"avg":36.6},
                "dog":{"min":37.5,"max":39.2,"avg":38.3},
                "cat":{"min":37.7,"max":39.2,"avg":38.5},
                "vehicle_engine":{"min":80,"max":110,"avg":95},
                "electronics":{"min":30,"max":80,"avg":50}}
    
    def classify_heat_source(self,temp_c):
        for source,temps in self.BODY_TEMPS.items():
            if temps["min"]<=temp_c<=temps["max"]:
                return {"source":source,"temperature":temp_c,"confidence":"HIGH"}
        if 35<=temp_c<=40: return {"source":"biological","temperature":temp_c,"confidence":"MEDIUM"}
        if temp_c>60: return {"source":"mechanical/electrical","temperature":temp_c,"confidence":"MEDIUM"}
        return {"source":"ambient","temperature":temp_c,"confidence":"LOW"}
    
    def generate_heatmap(self,width=80,height=60):
        """Generate simulated thermal data"""
        data=[]
        # Add background noise
        for y in range(height):
            row=[]
            for x in range(width):
                temp=20+random.gauss(0,2)
                # Add simulated hot spots
                if 30<=x<=35 and 25<=y<=35: temp=36+random.gauss(0,0.5)
                if 60<=x<=65 and 40<=y<=50: temp=45+random.gauss(0,2)
                row.append(round(temp,1))
            data.append(row)
        hot_spots=self.detect_hotspots_from_grid(data)
        return {"width":width,"height":height,"hot_spots":hot_spots}
    
    def detect_hotspots_from_grid(self,grid,threshold=30):
        hotspots=[]
        for y,row in enumerate(grid):
            for x,temp in enumerate(row):
                if temp>threshold:
                    hotspots.append({"x":x,"y":y,"temp":temp})
        return hotspots[:20]
