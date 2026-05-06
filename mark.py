name = "Mark Jayson"
age = 25
price = 99.99
is_active = True
items = ["medication", "t-shirt", "tarpaulin"]
products = [{"name": "Paracetamol", "qty": 50}, 
            {"name": "Amoxicillin", "qty": 30}]

# if-else
if age >= 18:
    print("Adult")
else:
    print("Minor")

# for loop
for item in items:
    print(f"Processing: {item}")

# while loop
count = 0
while count < 5:
    count += 1

def calculate_total(price, quantity):
    return price * quantity

result = calculate_total(100, 3)

print(result)