import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

np.random.seed(42)
random.seed(42)

n_rows = 20000  # Perfect size for capstone

# === PRIMARY FACT TABLE: Orders + Shipments ===
start_date = datetime(2024, 1, 1)
order_dates = [start_date + timedelta(days=random.randint(0, 730)) for _ in range(n_rows)]

data_orders = {
    'Shipment_ID': [f'SHIP-{100000 + i}' for i in range(n_rows)],
    'Order_Date': [d.strftime('%Y-%m-%d') for d in order_dates],
    'Ship_Date': [(d + timedelta(days=random.randint(0, 3))).strftime('%Y-%m-%d') for d in order_dates],
    'Delivery_Date': [(d + timedelta(days=random.randint(3, 10))).strftime('%Y-%m-%d') for d in order_dates],
    'Supplier_ID': np.random.randint(1, 201, n_rows),
    'Warehouse_ID': np.random.randint(1, 16, n_rows),
    'Store_ID': np.random.randint(1, 151, n_rows),
    'Product_ID': np.random.randint(1, 501, n_rows),
    'Quantity': np.random.randint(10, 501, n_rows),
    'Sales': np.random.normal(250, 120, n_rows).clip(50, 1200).round(2),
    'Profit': np.random.normal(65, 35, n_rows).clip(10, 450).round(2),
    'Returns_Amount': np.where(np.random.random(n_rows) < 0.12, 
                              np.random.normal(45, 30, n_rows).clip(5, 300).round(2), 0.0),
    'Transit_Time_Hours': np.random.randint(2, 49, n_rows),
    'Temperature_Celsius': np.random.normal(4.5, 2.8, n_rows).clip(-2, 15).round(2),
    'Temperature_Compliance': np.where(np.random.random(n_rows) < 0.94, "Compliant", "Violation"),
    'Crew_ID': np.random.randint(1, 81, n_rows),
    'Route_ID': np.random.randint(1, 51, n_rows),
    'Outbound_Delay_Hours': np.random.randint(0, 13, n_rows)
}

orders_df = pd.DataFrame(data_orders)
orders_df.to_csv('Orders.csv', index=False)          # Your main fact table
print(f"✅ Orders.csv created with {n_rows:,} rows")

# === SECONDARY TABLES (matching your existing files) ===

# Warehouses
warehouses = pd.DataFrame({
    'Warehouse_ID': range(1, 16),
    'Warehouse_Name': [f"DC-{chr(65+i)}" for i in range(15)],
    'City': ['Chicago','Los Angeles','New York','Dallas','Atlanta']*3,
    'State': ['IL','CA','NY','TX','GA']*3,
    'Capacity_Tons': np.random.randint(800, 5000, 15)
})
warehouses.to_csv('warehouses.csv', index=False)

# Suppliers
suppliers = pd.DataFrame({
    'Supplier_ID': range(1, 201),
    'Supplier_Name': [f"Supplier_{i}" for i in range(1,201)],
    'Product_Type': np.random.choice(['Produce','Dairy','Meat','Seafood'], 200),
    'Reliability_Score': np.random.randint(85, 100, 200)
})
suppliers.to_csv('suppliers.csv', index=False)

# Routes
routes = pd.DataFrame({
    'Route_ID': range(1, 51),
    'Route_Name': [f"Route-{i:02d}" for i in range(1,51)],
    'Distance_Miles': np.random.randint(50, 850, 50),
    'Vehicle_Type': np.random.choice(['Reefer Truck','Standard Truck'], 50),
    'Avg_Transit_Hours': np.random.randint(8, 36, 50)
})
routes.to_csv('routes.csv', index=False)

# Crew
crew = pd.DataFrame({
    'Crew_ID': range(1, 81),
    'Crew_Name': [f"Crew Member {i}" for i in range(1,81)],
    'Role': np.random.choice(['Picker','Packer','Loader','Inspector','Forklift'], 80),
    'Shift': np.random.choice(['Day','Evening','Night'], 80),
    'Performance_Score': np.random.randint(82, 99, 80),
    'Years_Experience': np.random.randint(1, 16, 80)
})
crew.to_csv('crew.csv', index=False)

# People (if needed for demographics)
people = pd.DataFrame({
    'Person_ID': range(1, 501),
    'Name': [f"Employee {i}" for i in range(1,501)],
    'Role': np.random.choice(['Store Manager','Warehouse Staff','Driver'], 500),
    'Location': np.random.choice(['IL','CA','NY','TX','GA'], 500)
})
people.to_csv('People.csv', index=False)

# Returns, Inbound, Outbound (simple linking tables)
returns = orders_df[['Shipment_ID', 'Returns_Amount']].copy()
returns = returns[returns['Returns_Amount'] > 0]
returns.to_csv('Returns.csv', index=False)

print("✅ All secondary CSVs populated successfully!")
print("Files ready: Orders.csv, warehouses.csv, suppliers.csv, routes.csv, crew.csv, People.csv, Returns.csv")