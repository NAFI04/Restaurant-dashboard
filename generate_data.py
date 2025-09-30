# generate_data.py
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os

np.random.seed(42)
n = 2000

areas = ["North Street","South Street","Pulivalam","Alivalam","Thapam","Nagai Road"]
dishes = ["Pizza","Burger","Biryani","Pasta","Sandwich","Sushi","Taco","Salad","Fried Rice","Paneer Butter Masala","Noodles","Kebab"]
start_date = datetime(2025,1,1)
order_list = []

for i in range(1, n+1):
    order_date = start_date + timedelta(days=np.random.randint(0, 120))
    order_time = (datetime.min + timedelta(minutes=np.random.randint(0, 24*60))).time().strftime("%H:%M")
    area = np.random.choice(areas, p=[0.2,0.2,0.15,0.25,0.1,0.1])
    dish = np.random.choice(dishes)
    base_delivery = {"North Street":22,"Pulivalam":30,"Thapam":36,"South Street":48,"Alivalam":40,"Nagai Road":55}[area]
    delivery_time = int(np.clip(np.random.normal(loc=base_delivery, scale=8), 10, 120))
    rating = np.clip(round(5 - (delivery_time - 20)/30 + np.random.normal(0,0.35), 1), 1.0, 5.0)
    price = int(np.random.choice([120,160,200,250,300,350], p=[0.15,0.2,0.25,0.2,0.1,0.1]))
    order_list.append({
        "Order_ID": 1000 + i,
        "Order_Date": order_date.strftime("%Y-%m-%d"),
        "Order_Time": order_time,
        "Customer_Area": area,
        "Dish_Name": dish,
        "Delivery_Time(mins)": delivery_time,
        "Rating": rating,
        "Price": price
    })

df = pd.DataFrame(order_list)
os.makedirs("data", exist_ok=True)
df.to_csv("data/food_delivery.csv", index=False)
print("Saved data/food_delivery.csv with", len(df), "rows")