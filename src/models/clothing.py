import item

class Clothing(item.Item):
    size = 0
    color = ""
    def __init__(self, name, serial_num, base_price, size, color):
        super().__init__(name, serial_num, base_price)
        self.size = size
        self.color = color

    def get_size(self):
        return self.size

    def get_color(self):
        return self.color