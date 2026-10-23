class Account:
    def __init__(self, username, pin):
        self.username = username
        self.__pin = pin

    def check_pin(self, entered_pin):
        return self.__pin == entered_pin

    def set_pin(self, new_pin):
        if isinstance(new_pin, str) and len(new_pin) == 4 and new_pin.isdigit():
            self.__pin = new_pin
            return "PIN updated successfully."
        else:
            return "Invalid PIN. Enter exactly 4 digits."

    def __str__(self):
        return f"Account username: {self.username}, PIN: ****"


my_account = Account("Aditya", "1234")

print(my_account.check_pin("1234"))
print(my_account.check_pin("5678"))

print(my_account.set_pin("5678"))

print(my_account.check_pin("5678"))

print(my_account)