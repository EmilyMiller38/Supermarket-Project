class Food(Item):
    expire_date = ""
    storage = ""
    def __init__(self, name, serial_num, base_price, expire_date, storage):
        super().__init__(name, serial_num, base_price)
        self.expire_date = expire_date
        self.storage = storage

    def get_expiry(self):
        return self.expire_date

    def get_storage(self):
        return self.storage