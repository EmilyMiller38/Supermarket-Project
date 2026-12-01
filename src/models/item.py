class Item:
    name = ""
    serial_num = ""
    base_price = 0.0
    def __init__(self, name, serial_num, base_price):
        self.name = name
        self.serial_num = serial_num
        self.base_price = base_price

    def get_name(self):
        return self.name

    def get_serial(self):
        return self.serial_num

    def get_price(self):
        return self.base.price