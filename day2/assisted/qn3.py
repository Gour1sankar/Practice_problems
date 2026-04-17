apple_gst = 0.12
orange_gst = 0.5

name=str(input("ENTER THE CUSTOMER NAME: "))
apple_price=int(input("ENTER THE APPLE PRICE: "))
apple_quantity=int(input("ENTER THE APPLE QUANTITY IN KG: "))
orange_price=int(input("ENTER THE ORANGE PRICE: "))
orange_quantity=int(input("ENTER THE ORANGE QUANTITY IN KG: "))

total_apple_price = apple_price * apple_quantity
total_orange_price = orange_price * orange_quantity

total_billing_apple = total_apple_price + apple_gst
total_billing_orange = total_orange_price + orange_gst


total_amount = total_billing_apple + total_billing_orange
total_round_amount = round(total_amount)

print(f"Customer name: {name}")
print(f"{"-"*74}")
print(f"|{'Item code':^10} | {'price/unit':^10} | {'unit':^5}"
      f"|{'price':^5}|{'GST':^5}|{'total w/ gst':^10}")
print(f"|{'Apple':^10} | {'Rs'+ str(apple_price):^10} | {apple_quantity:^5} | {'Rs' + str(total_apple_price):^5} | {apple_gst:^5} | {'Rs'+ str(total_billing_apple):^10}")
print(f"|{'Orange':^10} | {'Rs'+ str(orange_price):^10} | {orange_quantity:^5} | {'Rs' + str(total_orange_price):^5} | {orange_gst:^5} | {'Rs'+ str(total_billing_orange):^10}")
print(f"{"-"*74}")
print(f"total amount{' ' * 54} \u20B9 {total_amount:2f}")
print(f"total round{' '*54} \u20B9 {total_round_amount:2f}")
print(f"{'-'*74}")

