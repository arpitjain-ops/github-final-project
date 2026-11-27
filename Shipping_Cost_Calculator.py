def calculate_shipping_cost(weight):
    rate = 5
    return weight * rate

weight = float(input("Enter weight: "))
print(calculate_shipping_cost(weight))
