from standard_ride import StandardRide
from premium_ride import PremiumRide
from ride_dispatcher import RideDispatcher

def main():
    ride1 = StandardRide(distance_km=5.0)
    ride2 = StandardRide(distance_km=12.5)
    ride3 = PremiumRide(distance_km=8.0, snack=True)
    ride4 = PremiumRide(distance_km=15.0, snack=False)
    friday_night_queue = [ride1, ride2, ride3, ride4]

    dispatcher = RideDispatcher()
    dispatcher.process_ride_queue(friday_night_queue)

if __name__ == "__main__":
    main()
