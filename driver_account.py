
class User:
    def __init__(self, name):
        self.name = name


class DriverAccount(User):
    def __init__(self, name, vehicle_plate):
        super().__init__(name)
        self.vehicle_plate = vehicle_plate
        self.__rating = 5.0
        self.__total_trips = 0

    def add_rating(self, new_rating):
        if new_rating < 1.0 or new_rating > 5.0:
            raise ValueError("Invalid rating! Rating must be between 1 and 5.")

        total_rating = self.__rating * self.__total_trips + new_rating
        self.__total_trips += 1
        self.__rating = total_rating / self.__total_trips

    def get_rating_info(self):
        return (
            f"Driver: {self.name}\n"
            f"Vehicle Plate: {self.vehicle_plate}\n"
            f"Average Rating: {self.__rating:.2f}\n"
            f"Total Trips: {self.__total_trips}"
        )


driver1 = DriverAccount("Jerolf E. Matas", "ABC-123")
driver2 = DriverAccount("Mark Jason Saratao", "DEF-456")
driver3 = DriverAccount("Ading Balleres", "GHI-789")

driver1.add_rating(4.0)
driver1.add_rating(5.0)

driver2.add_rating(5.0)
driver2.add_rating(4.0)

driver3.add_rating(3.0)
driver3.add_rating(5.0)

drivers = [driver1, driver2, driver3]

for driver in drivers:
    print(driver.get_rating_info())
    print("--------------------")

try:
    driver1.add_rating(10.0)
except ValueError as e:
    print(e)


try:
    driver1.add_rating(10.0)
except ValueError as e:
    print(e)
