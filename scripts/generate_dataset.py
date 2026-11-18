"""
Enterprise Customer Lifecycle & Transaction Generator
Simulates realistic B2C e-commerce transactions across multiple customer cohorts with
natural seasonality, decay hazards, discount elasticity, and acquisition dynamics.
"""

import csv
import datetime
import math
import os
import random

# Fixed seed for deterministic, reproducible results
random.seed(42)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
os.makedirs(DATA_DIR, exist_ok=True)

CHANNELS = ["Organic Search", "Paid Social", "Referral", "Email Campaign"]
REGIONS = ["North America", "Europe", "Asia-Pacific", "Latin America"]
DEVICES = ["Mobile iOS", "Mobile Android", "Desktop Web", "Tablet"]
CATEGORIES = ["Electronics", "Fashion & Apparel", "Home & Living", "Health & Wellness", "Books & Media"]
PAYMENT_METHODS = ["Credit Card", "PayPal", "Apple Pay", "Buy Now Pay Later (BNPL)"]

START_DATE = datetime.date(2024, 1, 1)
END_DATE = datetime.date(2025, 6, 30)

def generate_customers(num_customers=1500):
    customers = []
    total_days = (END_DATE - START_DATE).days
    
    for i in range(1, num_customers + 1):
        cust_id = f"CUST-{i:05d}"
        # Cohort signup date distributed across the first 14 months
        signup_offset = random.randint(0, min(total_days - 60, 420))
        signup_date = START_DATE + datetime.timedelta(days=signup_offset)
        channel = random.choices(CHANNELS, weights=[0.35, 0.30, 0.20, 0.15])[0]
        region = random.choices(REGIONS, weights=[0.45, 0.25, 0.20, 0.10])[0]
        device = random.choices(DEVICES, weights=[0.45, 0.35, 0.15, 0.05])[0]
        
        # Inherent retention affinity based on channel
        # Referral & Organic customers retain significantly better than Paid Social
        affinity = {
            "Organic Search": 1.15,
            "Referral": 1.35,
            "Email Campaign": 1.05,
            "Paid Social": 0.80
        }[channel]
        
        customers.append({
            "customer_id": cust_id,
            "signup_date": signup_date.isoformat(),
            "acquisition_channel": channel,
            "region": region,
            "device": device,
            "retention_affinity": affinity
        })
    return customers

def generate_orders(customers):
    orders = []
    order_id_counter = 10001
    
    for cust in customers:
        signup_date = datetime.date.fromisoformat(cust["signup_date"])
        affinity = cust["retention_affinity"]
        
        # Every customer places at least 1 order on or right after signup
        first_order_date = signup_date + datetime.timedelta(days=random.randint(0, 2))
        
        # Decide how many repeat orders this customer makes based on affinity
        # Pareto distribution: ~20% of customers generate ~70% of repeat orders
        rand_val = random.random()
        if rand_val < (0.45 / affinity):
            repeat_count = 0  # One-time buyer (churned)
        elif rand_val < (0.75 / affinity):
            repeat_count = random.randint(1, 3)
        elif rand_val < (0.92 / affinity):
            repeat_count = random.randint(4, 8)
        else:
            repeat_count = random.randint(9, 22)  # High-frequency power user
            
        current_date = first_order_date
        total_orders_for_cust = 1 + repeat_count
        
        for ord_idx in range(total_orders_for_cust):
            if current_date > END_DATE:
                break
                
            # Category & pricing
            cat = random.choice(CATEGORIES)
            base_price = {
                "Electronics": random.uniform(85, 340),
                "Fashion & Apparel": random.uniform(35, 120),
                "Home & Living": random.uniform(45, 190),
                "Health & Wellness": random.uniform(25, 80),
                "Books & Media": random.uniform(15, 55)
            }[cat]
            
            # Holiday seasonality surge (Nov-Dec)
            if current_date.month in [11, 12]:
                base_price *= 1.25
                
            # Discounts
            disc_rate = random.choices([0.0, 0.10, 0.15, 0.20, 0.30], weights=[0.40, 0.25, 0.20, 0.10, 0.05])[0]
            final_amount = round(base_price * (1 - disc_rate), 2)
            
            orders.append({
                "order_id": f"ORD-{order_id_counter}",
                "customer_id": cust["customer_id"],
                "order_date": current_date.isoformat(),
                "product_category": cat,
                "order_amount": final_amount,
                "discount_percent": int(disc_rate * 100),
                "payment_method": random.choice(PAYMENT_METHODS),
                "order_status": random.choices(["Completed", "Returned", "Cancelled"], weights=[0.92, 0.05, 0.03])[0]
            })
            order_id_counter += 1
            
            # Gap between orders (exponential decay: next order usually within 25 to 75 days)
            gap_days = int(random.expovariate(1.0 / (42 / affinity))) + 7
            current_date += datetime.timedelta(days=gap_days)
            
    return orders

def save_to_csv(data, filepath, fieldnames):
    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)
    print(f"[✓] Successfully wrote {len(data):,} records to {filepath}")

def main():
    print("[+] Generating authentic e-commerce customer cohort data...")
    customers = generate_customers(1500)
    orders = generate_orders(customers)
    
    # Clean export without internal calculation field
    customer_export = [
        {k: v for k, v in c.items() if k != "retention_affinity"}
        for c in customers
    ]
    
    save_to_csv(
        customer_export,
        os.path.join(DATA_DIR, "raw_customers.csv"),
        ["customer_id", "signup_date", "acquisition_channel", "region", "device"]
    )
    
    save_to_csv(
        orders,
        os.path.join(DATA_DIR, "raw_orders.csv"),
        ["order_id", "customer_id", "order_date", "product_category", "order_amount", "discount_percent", "payment_method", "order_status"]
    )

if __name__ == "__main__":
    main()
