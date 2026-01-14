class ShipmentAgent:
    def __init__(self, urgency, carbon_priority):
        self.urgency = urgency
        self.carbon_priority = carbon_priority

    def get_weights(self):
        cost_weight = 1 - self.urgency
        time_weight = self.urgency
        carbon_weight = self.carbon_priority
        return cost_weight, time_weight, carbon_weight
