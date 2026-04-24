import pandas as pd
import numpy as np
from datetime import datetime, timedelta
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
    'inbound_shipment_id': [f'INB-{i:05d}' for i in range(1,n_inbound+1)],
    'supplier_id': np.random.choice(suppliers['supplier_id'], n_inbound),
    'warehouse_id': np.random.choice(warehouses['warehouse_id'], n_inbound),
    'product_type': np.random.choice(['Produce','Dairy','Meat','Seafood'], n_inbound),
    'shipment_date': pd.date_range(start='2024-01-01', periods=n_inbound, freq='h')[:n_inbound],
    'quantity_cases': np.random.randint(50,800, n_inbound),
    'temp_check_pass': np.random.choice([True, False], n_inbound, p=[0.92, 0.08]),
    'temp_avg_f': np.round(np.random.normal(38, 3, n_inbound),1),
    'temp_min_f': np.round(np.random.normal(35, 2, n_inbound),1),
    'temp_max_f': np.round(np.random.normal(41, 2, n_inbound),1)
})

# 4. Crew
crew = pd.DataFrame({
    'crew_id': [f'CRW-{i:03d}' for i in range(1,51)],
    'crew_name': ['Maria Lopez','Jamal Washington','Sarah Chen','Carlos Rivera']*12 + ['Emma Thompson'],
    'warehouse_id': np.random.choice(warehouses['warehouse_id'], 50),
    'role': np.random.choice(['Forklift Operator','Picker/Packer','Quality Inspector','Loader'],50),
    'shift': np.random.choice(['Day','Night'],50),
    'start_date': pd.date_range(start='2023-01-01', periods=50, freq='W'),
    'performance_score': np.round(np.random.normal(92, 5, 50),1),
    'errors_logged': np.random.randint(0,12,50),
    'on_time_rate': np.round(np.random.uniform(0.85,0.99,50),2)
})

# 5. Routes
routes = pd.DataFrame({
    'route_id': [f'RT-{i:03d}' for i in range(1,31)],
    'warehouse_id': np.random.choice(warehouses['warehouse_id'],30),
    'store_city': ['Indianapolis','Milwaukee','St. Louis','Omaha','Kansas City']*6,
    'store_state': ['IN','WI','MO','NE','KS']*6,
    'distance_miles': np.random.randint(80,420,30),
    'avg_transit_hours': np.round(np.random.uniform(2.5,8.5,30),1),
    'avg_speed_mph': np.random.randint(42,58,30),
    'on_time_rate': np.round(np.random.uniform(0.88,0.97,30),2)
})

# 6. Outbound Shipments (links to your Superstore orders)
n_outbound = 10000  # matches typical Superstore size
outbound = pd.DataFrame({
    'outbound_shipment_id': [f'OUT-{i:05d}' for i in range(1,n_outbound+1)],
    'order_id': [f'CA-2025-{random.randint(10000,99999)}' for _ in range(n_outbound)],  # matches Superstore format
    'warehouse_id': np.random.choice(warehouses['warehouse_id'], n_outbound),
    'route_id': np.random.choice(routes['route_id'], n_outbound),
    'ship_date': pd.date_range(start='2025-01-01', periods=n_outbound, freq='D')[:n_outbound],
    'delivery_date': pd.date_range(start='2025-01-02', periods=n_outbound, freq='D')[:n_outbound],
    'on_time': np.random.choice([True]*9 + [False], n_outbound),
    'delivery_delay_hours': np.round(np.random.exponential(1.2, n_outbound),1),
    'returned': np.random.choice(['Yes','No'], n_outbound, p=[0.08,0.92])
})

# 7. Crew Assignments
assignments = pd.DataFrame({
    'assignment_id': [f'ASG-{i:05d}' for i in range(1,8001)],
    'crew_id': np.random.choice(crew['crew_id'], 8000),
    'outbound_shipment_id': np.random.choice(outbound['outbound_shipment_id'], 8000),
    'assignment_date': pd.date_range(start='2025-01-01', periods=8000, freq='h')[:8000],
    'tasks_completed': np.random.randint(8,25,8000),
    'errors_made': np.random.randint(0,4,8000)
})

# Save all CSVs
warehouses.to_csv('warehouses.csv', index=False)
suppliers.to_csv('suppliers.csv', index=False)
inbound.to_csv('inbound_shipments.csv', index=False)
crew.to_csv('crew.csv', index=False)
routes.to_csv('routes.csv', index=False)
outbound.to_csv('outbound_shipments.csv', index=False)
assignments.to_csv('crew_assignments.csv', index=False)

print("✅ All 7 CSVs generated successfully!")
print("Files created:")
for f in ['warehouses.csv','suppliers.csv','inbound_shipments.csv','crew.csv','routes.csv','outbound_shipments.csv','crew_assignments.csv']:
    print(f"   • {f}")
