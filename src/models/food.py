"""
Child class of Item called Food that uses member variables
from items to make it's own product using it's own member variables.

No setters. The member variables are already initialized in __init__.
"""

import item
from enum import Enum

class StorageType(Enum):
    """
    The class StorageType uses Enum to categorize the 
    spicific items that belong in that category.
    """
    # This class uses Enum, which is used to categorize things like here
    UNKNOWN = 0
    COLD_STORAGE = 1
    HOT_STORAGE = 2
    WARM_STORAGE = 3
    COOL_STORAGE = 4

class Food(item.Item):
    # This class has all the info you need for food products
    expire_date = None
    storage = StorageType.UNKNOWN

    def __init__(self, name, serial_num, base_price, expire_date, storage):
        """
        Creates object for Food

        Args:
        expire_date: When item expires. e.g. 12/24/27.
        storage (string): Where item should be stored. 
                            Depends on StorageType to find category e.g. Milk : Cold

        Returns: None
        """
        super().__init__(name, serial_num, base_price)
        self.expire_date = expire_date
        self.storage = storage

    def get_expiry(self):
        # This function returns the date type for the expiry date
        return self.expire_date

    def get_storage(self):
        # This fuction returns where to store the product
        return self.storage