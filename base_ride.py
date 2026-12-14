from abc import ABC, abstractmethod

class Ride(ABC):
    def __init__(self, distance_km: float):
        self.distance_km = distance_km
        self.is_completed = False

    @abstractmethod
    def calculate_fare(self) -> float:
        pass

    @abstractmethod
    def start_ride(self) -> None:
        pass

    @abstractmethod
    def complete_ride(self) -> None:
        pass