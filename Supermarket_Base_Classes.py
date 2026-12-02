# Code for the base classes for the supermarket project.
class Store:
    def __init__(self, name, list_of_items):
        self.name = name
        self.list_of_items = list_of_items
    # Setters & Getters for each piece.
    def get_name(self):
        return self.name
    def set_name(self, name):
        self.name = name
    def get_list_of_items(self):
        return self.list_of_items
    def set_list_of_items(self, list_of_items):
        self.list_of_items = list_of_items

class Item:
    def __init__(self, name, serial_num, base_price):
        self.name = name
        self.base_price = base_price
        self.serial_num = serial_num
    # Setters & Getters for each piece.
    def get_name(self):
        return self.name
    def set_name(self, name):
        self.name = name
    def get_base_price(self):
        return self.base_price
    def set_base_price(self,base_price):
        self.price = base_price
    def get_serial_num(self):
        return self.serial_num
    def set_serial_num(self, serial_num):
        self.serial_num = serial_num

class Customer:
    def __init__(self, name, money):
        self.name = name
        self.money = money
    # Setters & Getters for each piece.
    def get_name(self):
        return self.name
    def set_name(self, name):
        self.name = name
    def get_money(self):
        return self.money
    def set_money(self, money):
        self.money = money
