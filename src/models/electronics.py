"""
Child class of Item called Electronics that uses member variables
from items to make it's own product using it's own member variables.

No setters. The member variables are already initialized in __init__.
"""

import item
from enum import Enum

class ElectronicsType(Enum):
    """
    The class ElectronicsType uses Enum to categorize the 
    spicific items that belong in that category.
    """
    # This class uses Enum, which is used to categorize things like these products
    UNKNOWN = 0
    PERSONAL_DEVICES = 1
    HOUSEHOLD_DEVICES = 2
    WEARABLES = 3,
    COMPUTE_DEVICES = 4
    ELECTRONIC_COMPONENTS = 5
    TOYS = 6


class Eletronics(item.Item):
    # This class has all the info that eletronic in the store usually need
    category = ElectronicsType.UNKNOWN
    warranty = ""
    def __init__(self, name, serial_num, base_price, category, warranty):
        """
        Creates object for Electronics
            
        Args:
        category: What category item is in for Electronics.
        Depends on ElectronicsType class. e.g. Apple Watch : Wearables
        warranty (string): How long the item is protected. e.g. iPhone : 1 Year
        
        Returns: None
        """
        super().__init__(name, serial_num, base_price)
        self.category = category
        self.storage = warranty

    
    def get_category(self):
        # This functions return which category the product was in
        return self.category

    def get_warranty(self):
        # This returns the warranty or how long the product is protected
        return self.warranty

