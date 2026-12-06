from abc import ABC, abstractmethod


class Employee(ABC):
    def __init__(self, name: str) -> None:
        self.name = name

    @abstractmethod
    def calculate_pay(self) -> float:
        """Return the pay for one month."""


class SalariedEmployee(Employee):
    def __init__(self, name: str, monthly_salary: float) -> None:
        super().__init__(name)
        if monthly_salary < 0:
            raise ValueError("Salary cannot be negative")
        self.monthly_salary = monthly_salary

    def calculate_pay(self) -> float:
        return self.monthly_salary


class HourlyEmployee(Employee):
    OVERTIME_THRESHOLD = 160
    OVERTIME_MULTIPLIER = 1.5

    def __init__(self, name: str, hourly_rate: float, hours_worked: float) -> None:
        super().__init__(name)
        if hourly_rate < 0 or hours_worked < 0:
            raise ValueError("Rate and hours cannot be negative")
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_pay(self) -> float:
        regular_hours = min(self.hours_worked, self.OVERTIME_THRESHOLD)
        overtime_hours = max(0, self.hours_worked - self.OVERTIME_THRESHOLD)
        return (
            regular_hours * self.hourly_rate
            + overtime_hours * self.hourly_rate * self.OVERTIME_MULTIPLIER
        )


class Manager(SalariedEmployee):
    def __init__(self, name: str, monthly_salary: float, bonus: float) -> None:
        super().__init__(name, monthly_salary)
        if bonus < 0:
            raise ValueError("Bonus cannot be negative")
        self.bonus = bonus

    def calculate_pay(self) -> float:
        return super().calculate_pay() + self.bonus

if __name__ == "__main__":
     employees: list[Employee] = [
          SalariedEmployee("Ali", 50000),
          HourlyEmployee("Mustufa",500, 170),
          Manager("Khan", 100000, 20000),


     ]

for e in employees:
     print(f"{e.name}: {e.calculate_pay():.2f}")
try:
        Employee("test")  # should fail: abstract class
except TypeError as err:
        print(f"TypeError: {err}")

try:
        HourlyEmployee("Bad", -10, 100)
except ValueError as err:
        print(f"ValueError: {err}")

     


     
