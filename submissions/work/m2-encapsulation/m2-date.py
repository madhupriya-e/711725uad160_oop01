class Date:
    def __init__(self, day, month, year):
        self.day = day
        self.month = month
        self.year = year

    @classmethod
    def from_string(cls, text):
        parts = text.split("/")
        return cls(int(parts[0]), int(parts[1]), int(parts[2]))

    @staticmethod
    def is_leap(year):
        if year % 400 == 0:
            return True
        if year % 100 == 0:
            return False
        return year % 4 == 0

    def describe(self):
        return f"{self.day:02d}/{self.month:02d}/{self.year}"


d = Date.from_string("15/08/1947")
print(d.describe())
print(Date.is_leap(2000))
print(Date.is_leap(1900))