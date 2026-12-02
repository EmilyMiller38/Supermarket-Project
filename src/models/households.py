"""
Child class of Item called Household that uses member variables
from items to make it's own product using it's own member variables.

No setters. The member variables are already initialized in __init__.
"""

import item
from enum import Enum


class Householdcategory(Enum):
    """
    The class Householdcategory uses Enum to categorize the 
    spicific items that belong in that category.
    """
    UNKNOWN = 0
    KITCHEN_APPLIANCES = 3
    FURNITURE = 5
    DECOR = 7
    CLOTHES = 8
    TOYS = 9
    STORAGE = 10


class Household(item.Item): 
    category = Householdcategory.UNKNOWN
    warranty = ""

    def __init__(self, name, serial_num, base_price, category, warranty):
        """
        Creates object for Households

        Args:
        category: What category item is in for Households.
                  Depends on Householdcategory class. e.g. Vase : Decor
        warranty (string): How long the item is protected. e.g. Sofa : 5 Years

        Returns: None
        """
        super().__init__(name, serial_num, base_price)
        self.category = category
        self.warranty = warranty


    def get_category(self):
        # This gets what catagory the item belongs in
        return self.category

    def get_warranty(self):
        # This function shows how long the product is protected
        return self.warranty