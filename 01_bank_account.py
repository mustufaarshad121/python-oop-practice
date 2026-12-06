class InsufficientFundsError(Exception):
    """Raised when a withdrawal exceeds the available balance."""


class BankAccount:
    def __init__(self, owner: str) -> None:
        self.owner = owner
        self._balance: float = 0.0

    @property
    def balance(self) -> float:
        return self._balance

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self._balance += amount

    def withdraw(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self._balance:
            raise InsufficientFundsError(
                f"Cannot withdraw {amount}; balance is {self._balance}"
            )
        self._balance -= amount


if __name__ == "__main__":
    account = BankAccount("Mustufa")
    account.deposit(500)
    account.withdraw(200)
    print(f"Balance: {account.balance}")

    try:
        account.withdraw(1000)
    except InsufficientFundsError as e:
        print(f"Error: {e}")

    try:
        account.deposit(-50)
    except ValueError as e:
        print(f"Error: {e}")