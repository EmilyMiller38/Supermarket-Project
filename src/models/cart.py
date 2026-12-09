import item

class Cart(object):
    lst_items = []

    def cost_items(self):
        sum = 0
        for item in self.lst_items:
            sum = sum + item.get_price()
        return sum

    def add_items(self, item):
        self.lst_items.append(item)

    def remove_item(self, item):
        self.lst_items.remove(item)

    def num_items(self):
        return len(self.lst_items)