class smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self.battery = battery
        
    def charge(self, amount):
        self.battery = min(100, self.battery + amount)
        print(f"{self.model} charged to {self.battery}%")
    def use(self, hours):
        self.battery = max(0, self.battery - hours * 10) # drains 10 per hour
        print(f"{self.model} used for {hours} hours, battery at {self.battery}%")



    