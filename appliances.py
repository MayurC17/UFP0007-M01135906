class Appliance:
    """Represent a household electrical appliance."""

    def __init__(self, name, power, hours):
        if not name.strip():
            raise ValueError("Appliance name cannot be empty.")

        if power <= 0:
            raise ValueError("Power must be greater than zero.")

        if not 0 <= hours <= 24:
            raise ValueError("Hours must be between 0 and 24.")

        self.name = name.strip()
        self.__power = power
        self.__hours = hours
        
    def energy(self):
        return self.__power * self.__hours / 1000

    def get_power(self):
        return self.__power

    def get_hours(self):
        return self.__hours
    
    def update_hours(self, new_hours):
        if 0 <= new_hours <= 24:
            self.__hours = new_hours
        else:
            raise ValueError("Hours must be between 0 and 24.")

    def category(self):
        return "General"


class CoolingAppliance(Appliance):
    """Represent a cooling appliance.""" 

    def category(self):
        return "Cooling"


class OtherAppliance(Appliance):
    """Represent other household appliances."""
    def category(self):
        return "Other"