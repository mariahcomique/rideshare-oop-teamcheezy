class PassengerAccount:
    def __init__(self, name):
        self.name = name
        self.__wallet_balance = 0.0

    def top_up_wallet(self, amount):
        if amount <= 0:
            raise ValueError("Amount cannot be negative.")
        self.__wallet_balance += amount
        print(f"{self.name}'s wallet has been topped up.")
        print(f"Current Balance: PHP {self.__wallet_balance:.2f}")

    def pay_for_ride(self, fare_amount):
        if fare_amount < 0:
            raise ValueError("Fare amount cannot be negative.")

        if self.__wallet_balance < fare_amount:
            raise ValueError("Insufficient funds! Please top-up.")

        self.__wallet_balance -= fare_amount
        print(f"Amount Paid: PHP {fare_amount:.2f}")
        print(f"Remaining Balance: PHP {self.__wallet_balance:.2f}")
