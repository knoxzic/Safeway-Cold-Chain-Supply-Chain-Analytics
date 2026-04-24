import pandas as pd
import numpy as np
import random

random.seed(42)
np.random.seed(42)

print("🚀 Generating full Safeway/Jewel-Osco supply chain CSVs...")

# 1. Warehouses
warehouses = pd.DataFrame({
    'warehouse_id': ['WH-001','WH-002','WH-003','WH-004'],
    'warehouse_name': ['Chicago Produce Hub','Denver Cold Storage','Phoenix Fresh Distribution','Seattle Northwest Depot'],
    'location_city': ['Chicago','Denver','Phoenix','Seattle'],
    'location_state': ['IL','CO','AZ','WA'],
    'primary_brand': ['Safeway','Jewel-Osco','Safeway','Safeway'],
    'capacity_sqft': [450000,320000,280000,410000],
    'established_date': ['2020-03-15','2019-11-01','2021-02-10','2018-08-22']
})

# 2. Suppliers
suppliers = pd.DataFrame({
    'supplier_id': [f'SUP-{i:03d}' for i in range(1,21)],
    'supplier_name': ['California Fresh Farms','Wisconsin Dairy Co.','Texas Citrus Growers','Florida Seafood Supply','Midwest Meat Packers']*4,
    'product_type': ['Produce','Dairy','Produce','Seafood','Meat']*4,
    'location_state': ['CA','WI','TX','FL','IA']*4,
    'contact_phone': [f'(555) {random.randint(100,999)}-{random.randint(1000,9999)}' for _ in range(20)],
    'avg_lead_time_days': np.random.randint(1,5,20)
})

# 3. Inbound Shipments (with temp checks)
n_inbound = 5000
inbound = pd.DataFrame({
    'inbound_shipment_id': [f'INB-{i:05d}' for i in range(1, n_inbound + 1)],
    'supplier_id': np.random.choice(suppliers['supplier_id'], n_inbound),
    'warehouse_id': np.random.choice(warehouses['warehouse_id'], n_inbound),
    'product_type': np.random.choice(['Produce','Dairy','Meat','Seafood'], n_inbound),
    'shipment_date': pd.date_range(start='2024-01-01', periods=n_inbound, freq='h')[:n_inbound],
    'quantity_cases': np.random.randint(50, 800, n_inbound),
    'temp_check_pass': np.random.choice([True, False], n_inbound, p=[0.92, 0.08]),
    'temp_avg_f': np.round(np.random.normal(38, 3, n_inbound), 1),
    'temp_min_f': np.round(np.random.normal(35, 2, n_inbound), 1),
    'temp_max_f': np.round(np.random.normal(41, 2, n_inbound), 1)
})

# 4. Crew
crew = pd.DataFrame({
    'crew_id': [f'CRW-{i:03d}' for i in range(1, 51)],
    'crew_name': ['Maria Lopez','Jamal Washington','Sarah Chen','Carlos Rivera'] * 12 + ['Emma Thompson'],
    'warehouse_id': np.random.choice(warehouses['warehouse_id'], 50),
    'role': np.random.choice(['Forklift Operator','Picker/Packer','Quality Inspector','Loader'], 50),
    'shift': np.random.choice(['Day','Night'], 50),
    'start_date': pd.date_range(start='