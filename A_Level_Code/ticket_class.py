class Ticket:
    def __init__(self, event_name, price):
        self.__event_name = event_name
        self.__price = price

    def get_price(self):
        return self.__price

    def set_price(self, new_price):
        if self.__price >= 0:
            self.__price = new_price
            return True
        return False

concert_ticket = Ticket("Concert", 25.00)
concert_ticket.set_price(30.00)

print(concert_ticket.get_price())