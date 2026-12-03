from standard_ride import StandardRide
from premium_ride import PremiumRide
from dispatcher import RideDispatcher

def main():
    ride1 = StandardRide(distance=5.0)
    ride2 = StandardRide(distance=12.5)
    ride3 = PremiumRide(distance=8.0, snacks=True)
    ride4 = PremiumRide(distance=15.0, snacks=False)

    friday_night_queue = [ride1, ride2, ride3, ride4]

    dispatcher = RideDispatcher()
    dispatcher.process_ride_queue(friday_night_queue)

if __name__ == "__main__":
    main()