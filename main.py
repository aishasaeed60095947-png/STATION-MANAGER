from models import FuelDispenser, CarWash

def main():
    # Create a list of different assets
    assets = [
        FuelDispenser(liters_sold=150.5, price_per_liter=1.45),
        FuelDispenser(liters_sold=200.0, price_per_liter=1.42),
        CarWash(washes_completed=45, price_per_wash=12.0),
        CarWash(washes_completed=30, price_per_wash=15.0)
    ]
    
    print("--- Station Manager Revenue Report ---")
    total_revenue = 0
    
    for i, asset in enumerate(assets, 1):
        revenue = asset.calculate_revenue()
        total_revenue += revenue
        print(f"Asset {i} ({type(asset).__name__}): ${revenue:,.2f}")
    
    print("-" * 38)
    print(f"Total Station Revenue: ${total_revenue:,.2f}")

if __name__ == "__main__":
    main()
