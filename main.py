inventory = [
    {"item_id": 1, "name": "Espresso", "unit_price": 2.50, "stock": 40},
    {"item_id": 2, "name": "Latte", "unit_price": 4.25, "stock": 25},
    {"item_id": 3, "name": "Cold Brew", "unit_price": 3.75, "stock": 30},
    {"item_id": 4, "name": "Mocha", "unit_price": 4.50, "stock": 20},
    {"item_id": 5, "name": "Blueberry Muffin", "unit_price": 2.95, "stock": 18},
]

orders = [
    {"Order_ID": "Order_101", "item_id": 2, "Quantity": 2, "Status": "Placed", "Total": 8.50},
    {"Order_ID": "Order_102", "item_id": 3, "Quantity": 1, "Status": "Placed", "Total": 3.75}
]

new_order_id_number = 103

#Create
# Query 1: Place a new order for an item and quantity.


# 1. Input:
# ...
item_id = int(input("Enter the Item ID to order: "))
quantity = int(input("Enter the quantity: "))


# 2. Process: Validating and creating order
# ...
exists = False
enough = False
for item in inventory:
    if item['item_id'] == item_id and quantity <= item['stock']:
        exists = True
        enough = True
        item['stock'] -= quantity
        new_order_id = "Order_" + str(new_order_id_number)
        new_order_id_number += 1
        orders.append(
           {
               "Order_ID": new_order_id,
               "item_id": item_id,
               "Quantity": quantity,
               "Status": "Placed",
               "Total": quantity * item['unit_price']
           }
       )
       
        break
    




# 3. Output:
# ...
if exists == True and enough == True:
    print("Order placed!")
    print(f"Stock remaining for {item['name']}: {item['stock']}")
else:
    print("Order could not be placed.")






#Read
# Query 2: View all orders placed for a particular item.
# Prompt the user for the item name.

# 1. Input:
# ...
search_item = input("Enter the item name to search (e.g. 'Latte'): ")



# 2. Process: Finding all orders for the item
# ...
for item in inventory:
    if item['name'] == search_item:
        item_id = item['item_id']
        break



# 3. Output:
# ...
for order in orders:
    if order['item_id'] == item_id:
        print(order)
    else:
        print("No orders.")

# Query 3: Total number of orders placed for "Cold Brew".

# 1. Input:
# ...
search_item = "Cold Brew"


# 2. Process: Order counting by item
# ...
order_count = 0

for item in inventory:
    if item['name'] == search_item:
        item_id = item['item_id']
        break

for order in orders:
    if order['item_id'] == item_id:
        order_count += 1
        

# 3. Output:
# ...
print(f"There have been {order_count} orders placed for {search_item}.")

#Update
# Query 4: Update item stock quantity by item id.

# 1. Input:
# ...
item_id = int(input("Enter ID of item to update: "))
new_stock = int(input("Enter new stock quantity: "))



# 2. Process: Mannual stock updating
# ...
for item in inventory:
    if item['item_id'] == item_id:
        item['stock'] = new_stock




# 3. Output:
# ...
print("Stock updated.")

#Remove/Delete
# Query 5: Cancel an order and restore stock.

# 1. Input:
# ...
cancel_order_id = input("Enter Order ID to cancel: ")


# 2. Process: Order cancellation
# ...
for order in orders:
    if order['Order_ID'] == cancel_order_id:
        order['Status'] = "cancelled"
        for item in inventory:
            if item['item_id'] == order['item_id']:
                item['stock'] += order['Quantity']
                break



# 3. Output:
# ...
print(f"{cancel_order_id} status changed to {order["Status"]} and {item['name']} stock increased by {order['Quantity']} back to {item['stock']}.")