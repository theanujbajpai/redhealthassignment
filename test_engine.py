# test_engine.py

import unittest
from engine import allocate_discounts

class TestDiscountEngine(unittest.TestCase):

    def test_normal_case(self):
        input_data = {
            "siteKitty": 10000,
            "salesAgents": [
                {"id": "A1", "performanceScore": 90, "seniorityMonths": 18, "targetAchievedPercent": 85, "activeClients": 12},
                {"id": "A2", "performanceScore": 70, "seniorityMonths": 6, "targetAchievedPercent": 60, "activeClients": 8}
            ]
        }
        result = allocate_discounts(input_data["siteKitty"], input_data["salesAgents"])
        total = sum([a["assignedDiscount"] for a in result["allocations"]])
        self.assertAlmostEqual(total, 10000.0, places=2)

    def test_all_same_scores(self):
        input_data = {
            "siteKitty": 10000,
            "salesAgents": [
                {"id": "A1", "performanceScore": 50, "seniorityMonths": 12, "targetAchievedPercent": 50, "activeClients": 5},
                {"id": "A2", "performanceScore": 50, "seniorityMonths": 12, "targetAchievedPercent": 50, "activeClients": 5}
            ]
        }
        result = allocate_discounts(input_data["siteKitty"], input_data["salesAgents"])
        for a in result["allocations"]:
            self.assertEqual(a["assignedDiscount"], 5000.0)

    def test_rounding_case(self):
        input_data = {
            "siteKitty": 100,
            "salesAgents": [
                {"id": "A1", "performanceScore": 99, "seniorityMonths": 12, "targetAchievedPercent": 50, "activeClients": 5},
                {"id": "A2", "performanceScore": 1, "seniorityMonths": 12, "targetAchievedPercent": 50, "activeClients": 5}
            ]
        }
        result = allocate_discounts(input_data["siteKitty"], input_data["salesAgents"])
        total = round(sum([a["assignedDiscount"] for a in result["allocations"]]), 2)
        self.assertEqual(total, 100.0)

if __name__ == '__main__':
    unittest.main()
