from base_ride import Ride

class StandardRide(Ride):
    def __init__(self, distance_km: float):
        super().__init__(distance_km)
        self.__base_rate = 5.00

    def calculate_fare(self) -> float:
        return self.__base_rate + (self.distance_km * 1.50)

    def start_ride(self):
        print(f"Starting standard ride for {self.distance_km} km.")

    def complete_ride(self):
        self.is_completed = True
        fare = self.calculate_fare()
        print(f"[StandardRide] Completed ({self.distance_km} km) — Fare: ₱{fare:.2f}")
