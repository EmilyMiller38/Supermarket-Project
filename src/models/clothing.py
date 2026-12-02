"""
Child class of Item called Household that uses member variables
from items to make it's own product using it's own member variables.

No setters. The member variables are already initialized in __init__.
"""

import item

class Clothing(item.Item):
    # This class uses size and color to show user clothing info
    size = 0
    color = ""
    def __init__(self, name, serial_num, base_price, size, color):
        """
        Creates object for Clothing
            
        Args:
        size (string): If the clohing can fit your size. e.g. Shirt : M
        color (string): Clothing color. e.g. Dress : Gold
            
        Returns: None
        """
        super().__init__(name, serial_num, base_price)
        self.size = size
        self.color = color

    def get_size(self):
        # This function returns product size
        return self.size

    def get_color(self):
        # This function returns product color
        return self.color