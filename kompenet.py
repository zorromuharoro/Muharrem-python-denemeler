components = ("Resistor", "Capacitor", "Inductor")

prices = [10, 20, 15]

class Compenent:
    def __init__(self, name, price):
        self.name = name
        self.price = price

discount = lambda price: price * 0.9

print("Bileşenler ve fiyatları:")

for comp, price in zip(components, prices):
    if price > 15:
        print(f"{comp} pahalı: ${price}")
    else:
        print(f"{comp} uygun fiyatlı: ${price}")

i = 0
while i < len(prices):
    print(f"{components[i]} için indirimli fiyat: ${discount(prices[i])}")
    i += 1

def total_cost(comp_list):
    total = 0
    for comp in comp_list:
        total += comp.price
    return total

comp_objects = [Compenent(name, price) for name, price in zip(components, prices)]
print("Toplam maliyet:", total_cost(comp_objects))        