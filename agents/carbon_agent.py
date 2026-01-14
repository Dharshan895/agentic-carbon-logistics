EMISSION_FACTORS = {
    "Ship": 10,
    "Rail": 20,
    "Truck": 60,
    "Air": 150
}

class CarbonAgent:
    def estimate(self, mode, distance):
        factor = EMISSION_FACTORS.get(mode, 50)
        return factor * distance
