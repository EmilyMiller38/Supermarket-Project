"""
This is the base class of all the Items. Anything that is common
to all items can be added here as a member variable.

No setters are defined as we are initializing all the member variables
in the init method

To create an item example:
item = Item("mango", "SN001", 1.2)
"""
class Item(object):
    # Base class to define the common members in all child classes.
    name = ""
    serial_num = ""
    base_price = 0.0

    def __init__(self, name, serial_num, base_price):
        """
        Creates object for an Item

        Args:
        name (string): Name of the item
        serial_num (string): Serial number of the item e.g. SN0001
        base_price (float): 100

        Returns: None
        """
        self.name = name
        self.serial_num = serial_num
        self.base_price = base_price
    
    # The member variables go through __init__ function which will be used to construct the class.
    def get_name(self):
        """
        This function gets the name of the product

        Returns: Name of the Item
        """
        return self.name

    def get_serial(self):
        # This function gets the serial number of the product
        return self.serial_num
        
    def get_price(self):
        # This function gets the price of the product
        return self.base.price
 