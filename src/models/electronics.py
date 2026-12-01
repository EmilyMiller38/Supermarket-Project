class Eletronics(Item):
    category = ""
    warranty = ""
    def __init__(self, name, serial_num, base_price, category, warranty):
        super().__init__(name, serial_num, base_price)
        self.category = category
        self.storage = warranty

    def get_category(self):
        return self.category

    def get_warranty(self):
        return self.warranty
