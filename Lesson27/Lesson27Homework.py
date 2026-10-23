class DailyDataHelper:
    def __init__(self, name="Daily Data", values=None):
        self.name = name

        if values is None:
            self.values = []
        else:
            self.values = values

        print(f"{self.name} created!")

    def show_data(self):
        print(f"\n{self.name}:")

        if len(self.values) == 0:
            print("No data available.")
        else:
            for index, value in enumerate(self.values):
                print(f"{index}: {value}")

    def add_data(self, value):
        self.values.append(value)
        print(f"Added: {value}")

    def find_value(self, search_value):
        for index, value in enumerate(self.values):
            if value == search_value:
                print(f"{search_value} found at index {index}")
                return index

        print(f"{search_value} was not found.")
        return -1

    def average(self):
        if len(self.values) == 0:
            print("There is no data to average.")
            return 0

        total = sum(self.values)
        avg = total / len(self.values)

        print(f"Average: {avg}")
        return avg

    def __del__(self):
        print(f"{self.name} object has been removed.")

data = DailyDataHelper("Daily Temperatures", [28, 30, 31, 29, 32])
data.show_data()
data.add_data(33)
data.show_data()
data.find_value(31)
data.average()