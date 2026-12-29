import os

def create_clean_csvs():
    # Create clean products.csv
    products_content = """product_id,name,category,description,price,cost_price,quantity,reorder_level,sku,created_at
1,iPhone 14 Pro,Electronics,Latest Apple smartphone with A16 Bionic chip and advanced camera system,999.99,750.00,45,10,ELEC-IP14P-001,2023-01-15
2,Samsung Galaxy S23,Electronics,Android flagship with Snapdragon 8 Gen 2 processor,899.99,650.00,32,10,ELEC-SGS23-002,2023-02-20
3,MacBook Pro 14,Electronics,Professional laptop with M2 Pro chip for creatives,1999.99,1500.00,18,5,ELEC-MBP14-003,2023-01-10
4,iPad Air,Electronics,Versatile tablet with M1 chip for work and entertainment,599.99,450.00,56,10,ELEC-IPDA-004,2023-03-05
5,Sony WH-1000XM4,Electronics,Industry-leading noise canceling wireless headphones,349.99,250.00,72,15,ELEC-SONYH-005,2023-02-28
6,Apple Watch Series 8,Electronics,Smartwatch with advanced health monitoring features,399.99,300.00,38,10,ELEC-AWS8-006,2023-03-15
7,Dell XPS 13,Electronics,Ultra-thin business laptop with InfinityEdge display,1199.99,900.00,24,5,ELEC-DXPS-007,2023-01-25
8,PlayStation 5,Electronics,Next-gen gaming console with 4K graphics,499.99,400.00,15,8,ELEC-PS5-008,2023-02-10
9,Nintendo Switch,Electronics,Hybrid gaming console for home and on-the-go,299.99,220.00,41,10,ELEC-NSW-009,2023-03-01
10,Bose SoundLink,Electronics,Portable Bluetooth speaker with deep loud sound,129.99,90.00,63,15,ELEC-BOSE-010,2023-02-15
11,Men's Casual Shirt,Clothing,Cotton blend casual shirt for everyday wear,29.99,15.00,120,20,CLOTH-MCS-011,2023-01-20
12,Women's Jeans,Clothing,Slim fit denim jeans with stretch comfort,49.99,25.00,88,15,CLOTH-WJ-012,2023-02-05
13,Running Shoes,Clothing,Lightweight athletic shoes with cushion technology,79.99,40.00,95,20,CLOTH-RS-013,2023-03-10
14,Winter Jacket,Clothing,Waterproof insulated jacket for cold weather,129.99,70.00,42,10,CLOTH-WJ-014,2023-01-30
15,Summer Dress,Clothing,Floral print cotton dress for warm weather,39.99,20.00,67,15,CLOTH-SD-015,2023-03-20
16,Sports T-shirt,Clothing,Moisture-wicking athletic shirt for workouts,24.99,12.00,150,25,CLOTH-ST-016,2023-02-25
17,Formal Suit,Clothing,Business professional suit for formal occasions,199.99,120.00,28,8,CLOTH-FS-017,2023-01-12
18,Leather Boots,Clothing,Durable leather work boots with safety toe,89.99,50.00,53,12,CLOTH-LB-018,2023-02-18
19,Kids Hoodie,Clothing,Comfortable children's hoodie with fun designs,34.99,18.00,112,20,CLOTH-KH-019,2023-03-08
20,Yoga Pants,Clothing,Stretchy fitness pants for yoga and exercise,29.99,15.00,136,25,CLOTH-YP-020,2023-02-22
21,Coffee Maker,Home & Kitchen,Programmable drip coffee maker with timer,49.99,30.00,78,15,HOME-CM-021,2023-01-18
22,Air Fryer,Home & Kitchen,Healthy cooking appliance with digital controls,79.99,45.00,45,10,HOME-AF-022,2023-02-12
23,Blender,Home & Kitchen,High-speed kitchen blender for smoothies,39.99,22.00,92,20,HOME-BL-023,2023-03-14
24,Cookware Set,Home & Kitchen,Non-stick 10-piece cookware set,129.99,75.00,36,8,HOME-CS-024,2023-01-22
25,Vacuum Cleaner,Home & Kitchen,Bagless upright vacuum with HEPA filter,199.99,120.00,29,6,HOME-VC-025,2023-02-28
26,Food Processor,Home & Kitchen,Multi-functional kitchen tool for food prep,89.99,55.00,51,12,HOME-FP-026,2023-03-06
27,Toaster Oven,Home & Kitchen,Countertop convection oven with baking function,59.99,35.00,64,15,HOME-TO-027,2023-02-08
28,Stand Mixer,Home & Kitchen,Professional kitchen mixer with attachments,299.99,200.00,22,5,HOME-SM-028,2023-01-14
29,Electric Kettle,Home & Kitchen,Fast-boiling water kettle with auto shut-off,29.99,16.00,105,20,HOME-EK-029,2023-03-18
30,Cutlery Set,Home & Kitchen,Stainless steel knife set with block,69.99,38.00,58,12,HOME-CS-030,2023-02-24
31,Python Programming,Books,Complete guide to Python programming language,39.99,20.00,89,20,BOOK-PP-031,2023-01-16
32,Data Science Handbook,Books,Comprehensive data analysis techniques guide,49.99,25.00,76,15,BOOK-DSH-032,2023-02-19
33,Business Strategy,Books,Corporate strategy and management guide,34.99,17.00,102,25,BOOK-BS-033,2023-03-12
34,Cookbook Collection,Books,500+ recipes from around the world,24.99,12.00,145,30,BOOK-CC-034,2023-02-02
35,Science Fiction Novel,Books,Bestselling sci-fi book series,14.99,7.00,198,40,BOOK-SFN-035,2023-03-24
36,History of Technology,Books,Tech evolution timeline and innovations,29.99,14.00,83,20,BOOK-HOT-036,2023-01-28
37,Children's Storybook,Books,Illustrated kids book with moral stories,12.99,6.00,167,35,BOOK-CS-037,2023-02-14
38,Self-Help Guide,Books,Personal development and growth strategies,19.99,9.00,124,25,BOOK-SHG-038,2023-03-07
39,Art & Design,Books,Creative techniques and design principles,44.99,22.00,67,15,BOOK-AD-039,2023-02-26
40,Travel Guide,Books,World travel destinations and tips,21.99,10.00,98,20,BOOK-TG-040,2023-01-31
41,Yoga Mat,Sports & Outdoors,Non-slip exercise mat for yoga and fitness,24.99,12.00,134,25,SPORT-YM-041,2023-01-19
42,Dumbbell Set,Sports & Outdoors,Adjustable weight set for home workouts,89.99,50.00,47,10,SPORT-DS-042,2023-02-21
43,Tennis Racket,Sports & Outdoors,Professional tennis equipment,129.99,80.00,38,8,SPORT-TR-043,2023-03-16
44,Camping Tent,Sports & Outdoors,4-person outdoor tent for camping,149.99,90.00,26,6,SPORT-CT-044,2023-02-07
45,Bicycle,Sports & Outdoors,Mountain bike with 21-speed gear system,299.99,200.00,19,4,SPORT-BI-045,2023-01-23
46,Fishing Rod,Sports & Outdoors,Complete fishing kit with reel and line,59.99,35.00,71,15,SPORT-FR-046,2023-03-19
47,Basketball,Sports & Outdoors,Official size basketball for indoor/outdoor,29.99,15.00,108,20,SPORT-BB-047,2023-02-11
48,Hiking Backpack,Sports & Outdoors,50L outdoor backpack with hydration system,79.99,45.00,53,12,SPORT-HB-048,2023-01-26
49,Swimming Goggles,Sports & Outdoors,Anti-fog swim gear for competitive swimming,19.99,9.00,156,30,SPORT-SG-049,2023-03-21
50,Soccer Ball,Sports & Outdoors,Professional match ball for soccer,34.99,18.00,92,18,SPORT-SB-050,2023-02-16"""

    with open('data/products.csv', 'w', encoding='utf-8') as f:
        f.write(products_content)
    
    print("✅ Created clean products.csv")
    
    # Create clean employees.csv
    employees_content = """employee_id,name,email,phone,role,hire_date,salary
1,John Smith,john.smith@company.com,+1-555-0101,Sales Manager,2022-01-15,65000.00
2,Sarah Johnson,sarah.j@company.com,+1-555-0102,Sales Associate,2022-03-20,45000.00
3,Mike Davis,mike.davis@company.com,+1-555-0103,Store Manager,2021-11-10,75000.00
4,Emily Wilson,emily.w@company.com,+1-555-0104,Sales Associate,2023-01-08,42000.00
5,David Brown,david.b@company.com,+1-555-0105,Inventory Manager,2022-06-15,58000.00
6,Lisa Garcia,lisa.g@company.com,+1-555-0106,Cashier,2023-03-01,38000.00
7,Robert Miller,robert.m@company.com,+1-555-0107,Sales Associate,2022-09-12,46000.00
8,Jennifer Lee,jennifer.lee@company.com,+1-555-0108,Assistant Manager,2022-02-28,52000.00
9,Christopher Chen,chris.chen@company.com,+1-555-0109,Inventory Specialist,2023-02-14,41000.00
10,Amanda Taylor,amanda.t@company.com,+1-555-0110,Sales Associate,2022-12-01,44000.00
11,Michael Rodriguez,michael.r@company.com,+1-555-0111,Cashier,2023-04-10,37500.00
12,Jessica Wang,jessica.w@company.com,+1-555-0112,Sales Associate,2022-08-22,45500.00"""

    with open('data/employees.csv', 'w', encoding='utf-8') as f:
        f.write(employees_content)
    
    print("✅ Created clean employees.csv")
    
    # Create clean sales.csv (first 50 records)
    sales_content = """sale_id,product_id,quantity,unit_price,total_amount,sale_date,employee_id,customer_name,payment_method
1,15,2,39.99,79.98,2024-01-15 10:30:00,3,Emily Davis,card
2,8,1,499.99,499.99,2024-01-15 11:15:00,1,Walk-in Customer,cash
3,22,1,79.99,79.99,2024-01-15 12:45:00,4,John Smith,digital
4,5,1,349.99,349.99,2024-01-15 14:20:00,2,Sarah Wilson,card
5,31,3,39.99,119.97,2024-01-15 15:10:00,5,Mike Johnson,cash
6,12,2,49.99,99.98,2024-01-16 09:45:00,3,Walk-in Customer,card
7,3,1,1999.99,1999.99,2024-01-16 11:30:00,1,David Brown,digital
8,18,1,89.99,89.99,2024-01-16 13:15:00,4,Jennifer Lee,cash
9,27,1,59.99,59.99,2024-01-16 14:50:00,2,Robert Miller,card
10,44,1,149.99,149.99,2024-01-16 16:25:00,5,Walk-in Customer,digital
11,9,2,299.99,599.98,2024-01-17 10:10:00,3,Lisa Garcia,cash
12,25,1,199.99,199.99,2024-01-17 11:55:00,1,Walk-in Customer,card
13,38,2,19.99,39.98,2024-01-17 13:40:00,4,Michael Chen,digital
14,50,1,34.99,34.99,2024-01-17 15:05:00,2,Amanda Taylor,cash
15,7,1,1199.99,1199.99,2024-01-18 09:30:00,5,Walk-in Customer,card
16,20,3,29.99,89.97,2024-01-18 11:20:00,3,Christopher Lee,digital
17,33,1,34.99,34.99,2024-01-18 13:45:00,1,Walk-in Customer,cash
18,42,1,89.99,89.99,2024-01-18 15:30:00,4,Jessica Wang,card
19,11,2,29.99,59.98,2024-01-19 10:05:00,2,Walk-in Customer,digital
20,29,1,29.99,29.99,2024-01-19 12:15:00,5,Daniel Kim,cash
21,1,1,999.99,999.99,2024-01-19 14:00:00,3,Walk-in Customer,card
22,16,4,24.99,99.96,2024-01-19 15:45:00,1,Maria Rodriguez,digital
23,35,5,14.99,74.95,2024-01-20 09:50:00,4,Walk-in Customer,cash
24,48,1,79.99,79.99,2024-01-20 11:35:00,2,James Wilson,card
25,24,1,129.99,129.99,2024-01-20 13:20:00,5,Walk-in Customer,digital
26,6,1,399.99,399.99,2024-01-21 10:25:00,3,Patricia Moore,cash
27,13,2,79.99,159.98,2024-01-21 12:10:00,1,Walk-in Customer,card
28,40,1,21.99,21.99,2024-01-21 14:35:00,4,Richard Martin,digital
29,46,1,59.99,59.99,2024-01-22 09:40:00,2,Walk-in Customer,cash
30,2,1,899.99,899.99,2024-01-22 11:55:00,5,Linda Anderson,card
31,19,2,34.99,69.98,2024-01-22 13:30:00,3,Walk-in Customer,digital
32,30,1,69.99,69.99,2024-01-22 15:15:00,1,Thomas Jackson,cash
33,4,1,599.99,599.99,2024-01-23 10:00:00,4,Walk-in Customer,card
34,17,1,199.99,199.99,2024-01-23 12:25:00,2,Karen White,digital
35,39,1,44.99,44.99,2024-01-23 14:10:00,5,Walk-in Customer,cash
36,10,2,129.99,259.98,2024-01-24 09:35:00,3,Steven Harris,card
37,26,1,89.99,89.99,2024-01-24 11:20:00,1,Walk-in Customer,digital
38,45,1,299.99,299.99,2024-01-24 13:45:00,4,Nancy Clark,cash
39,32,2,49.99,99.98,2024-01-25 10:15:00,2,Walk-in Customer,card
40,21,1,49.99,49.99,2024-01-25 12:30:00,5,Paul Lewis,digital
41,14,1,129.99,129.99,2024-01-25 14:05:00,3,Walk-in Customer,cash
42,37,3,12.99,38.97,2024-01-26 09:50:00,1,Mark Young,card
43,49,2,19.99,39.98,2024-01-26 11:35:00,4,Walk-in Customer,digital
44,28,1,299.99,299.99,2024-01-26 13:20:00,2,Laura Hall,cash
45,23,1,39.99,39.99,2024-01-27 10:25:00,5,Walk-in Customer,card
46,41,2,24.99,49.98,2024-01-27 12:10:00,3,Kevin King,digital
47,34,1,24.99,24.99,2024-01-27 14:35:00,1,Walk-in Customer,cash
48,47,1,29.99,29.99,2024-01-28 09:40:00,4,Susan Scott,card
49,36,1,29.99,29.99,2024-01-28 11:55:00,2,Walk-in Customer,digital
50,43,1,129.99,129.99,2024-01-28 13:30:00,5,Brian Green,cash"""

    with open('data/sales.csv', 'w', encoding='utf-8') as f:
        f.write(sales_content)
    
    print("✅ Created clean sales.csv")

    # Create clean inventory.csv
    inventory_content = """inventory_id,product_id,quantity_in_stock,last_updated,min_stock_level,max_stock_level
1,1,45,2024-03-01 14:30:00,10,100
2,2,32,2024-03-01 14:30:00,10,80
3,3,18,2024-03-01 14:30:00,5,50
4,4,56,2024-03-01 14:30:00,10,100
5,5,72,2024-03-01 14:30:00,15,150
6,6,38,2024-03-01 14:30:00,10,80
7,7,24,2024-03-01 14:30:00,5,40
8,8,15,2024-03-01 14:30:00,8,30
9,9,41,2024-03-01 14:30:00,10,80
10,10,63,2024-03-01 14:30:00,15,120
11,11,120,2024-03-01 14:30:00,20,200
12,12,88,2024-03-01 14:30:00,15,150
13,13,95,2024-03-01 14:30:00,20,180
14,14,42,2024-03-01 14:30:00,10,80
15,15,67,2024-03-01 14:30:00,15,120
16,16,150,2024-03-01 14:30:00,25,250
17,17,28,2024-03-01 14:30:00,8,50
18,18,53,2024-03-01 14:30:00,12,100
19,19,112,2024-03-01 14:30:00,20,180
20,20,136,2024-03-01 14:30:00,25,220
21,21,78,2024-03-01 14:30:00,15,120
22,22,45,2024-03-01 14:30:00,10,80
23,23,92,2024-03-01 14:30:00,20,150
24,24,36,2024-03-01 14:30:00,8,60
25,25,29,2024-03-01 14:30:00,6,40
26,26,51,2024-03-01 14:30:00,12,80
27,27,64,2024-03-01 14:30:00,15,100
28,28,22,2024-03-01 14:30:00,5,30
29,29,105,2024-03-01 14:30:00,20,160
30,30,58,2024-03-01 14:30:00,12,90
31,31,89,2024-03-01 14:30:00,20,150
32,32,76,2024-03-01 14:30:00,15,120
33,33,102,2024-03-01 14:30:00,25,180
34,34,145,2024-03-01 14:30:00,30,220
35,35,198,2024-03-01 14:30:00,40,300
36,36,83,2024-03-01 14:30:00,20,130
37,37,167,2024-03-01 14:30:00,35,250
38,38,124,2024-03-01 14:30:00,25,200
39,39,67,2024-03-01 14:30:00,15,100
40,40,98,2024-03-01 14:30:00,20,150
41,41,134,2024-03-01 14:30:00,25,200
42,42,47,2024-03-01 14:30:00,10,80
43,43,38,2024-03-01 14:30:00,8,60
44,44,26,2024-03-01 14:30:00,6,40
45,45,19,2024-03-01 14:30:00,4,25
46,46,71,2024-03-01 14:30:00,15,100
47,47,108,2024-03-01 14:30:00,20,160
48,48,53,2024-03-01 14:30:00,12,80
49,49,156,2024-03-01 14:30:00,30,220
50,50,92,2024-03-01 14:30:00,18,140"""

    with open('data/inventory.csv', 'w', encoding='utf-8') as f:
        f.write(inventory_content)
    
    print("✅ Created clean inventory.csv")

if __name__ == '__main__':
    create_clean_csvs()