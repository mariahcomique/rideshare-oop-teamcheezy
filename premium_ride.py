from base_ride import Ride

class PremiumRide(Ride):

    def __init__(self, distance_km, snack="Bottled Water & Chips"):
        super().__init__(distance_km)
        self.__starting_price = 15.00
        self.__free_snack = snack

    def calculate_fare(self):
        return self.__starting_price + (self.distance_km * 3.00)

    def start_ride(self):
        print("Starting Premium Ride. Enjoy!")

    def complete_ride(self):
        self.is_completed = True

        print("\n====PREMIUM VIP RECIEPT====")
        print(f"Fare Price: Php {self.calculate_fare():.2f}")
        print(f"Complimentary Snack: {self.__free_snack}")
        print("Thank you for choosing our Premium Service")

    def get_snack(self):
        return self.__free_snack
