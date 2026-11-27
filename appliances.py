class Appliance:
    def __init__(self, name, power, hours):
        self.name = name
        self.__power = power
        self.__hours = hours

    def energy(self):
        return self.__power * self.__hours / 1000
    
    def update_hours(self, new_hours):
        if 0 <= new_hours <= 24:
            self.__hours = new_hours
        else:
            raise ValueError("Hours must be between 0 and 24.")

    def category(self):
        return "General"


class CoolingAppliance(Appliance):
    def category(self):
        return "Cooling"


class OtherAppliance(Appliance):
    def category(self):
        return "Other"