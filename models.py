from abc import ABC, abstractmethod

class StationAsset(ABC):
    """Abstract Base Class for all station assets."""
    
    @abstractmethod
    def calculate_revenue(self):
        """Enforce revenue calculation logic for each asset."""
        pass

class FuelDispenser(StationAsset):
    """Asset representing a fuel dispenser."""
    
    def __init__(self, liters_sold, price_per_liter):
        self.liters_sold = liters_sold
        self.price_per_liter = price_per_liter
    
    def calculate_revenue(self):
        """Revenue = liters sold * price per liter."""
        return self.liters_sold * self.price_per_liter

class CarWash(StationAsset):
    """Asset representing a car wash."""
    
    def __init__(self, washes_completed, price_per_wash):
        self.washes_completed = washes_completed
        self.price_per_wash = price_per_wash
    
    def calculate_revenue(self):
        """Revenue = washes completed * price per wash."""
        return self.washes_completed * self.price_per_wash
