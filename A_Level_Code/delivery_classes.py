class Delivery:
    def cost(self, distance):
        return distance * 100

class StandardDelivery(Delivery):
    def cost(self, distance):
        return 3.00 + distance * 0.50

class ExpressDelivery(Delivery):
    def cost(self, distance):
        return 8.00 + distance * 0.75

class SameDayDeliver(Delivery):
    def cost(self, distance):
        return 12.00 + distance * 1.00

deliveries = [Delivery(), StandardDelivery(), ExpressDelivery()]
for item in deliveries:
    print(item.cost(distance=4))