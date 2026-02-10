import unittest,sys,os
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from thermal_eye.core import ThermalAnalyzer

class TestThermal(unittest.TestCase):
    def test_human(self):
        t=ThermalAnalyzer()
        r=t.classify_heat_source(36.6)
        self.assertEqual(r["source"],"human")
    def test_vehicle(self):
        t=ThermalAnalyzer()
        r=t.classify_heat_source(95)
        self.assertEqual(r["source"],"vehicle_engine")
    def test_heatmap(self):
        t=ThermalAnalyzer()
        r=t.generate_heatmap(40,30)
        self.assertEqual(r["width"],40)

if __name__=="__main__": unittest.main()
