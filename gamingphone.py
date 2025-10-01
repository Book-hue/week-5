class gamingphone(smartphone):
    def __init__(self, brand, model, storage, cooling_system):
        super().__init__(brand, model, storage)
        self.cooling_system = cooling_system
    def use (self, hours):
        self.battery = max(0, self.battery - hours * 20)
        print(f"{self.model} (Gaming mode) battery is now at {self.battery}%")
        