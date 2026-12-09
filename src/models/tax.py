class Tax:
    state_tax = {}
    def __init__(self):
         with open("/Users/jackie/workspace/Supermarket-Project/src/models/states.txt", "r") as file:
            for line in file:
                key, value = line.strip().split(":", 1)
                self.state_tax[key.strip()] = value.strip()

    def get_tax(self, name):
        if name not in self.state_tax:
            return 0
        return self.state_tax[name]