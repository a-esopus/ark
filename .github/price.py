def calculate_price(quantity, price):
    if quantity > 0:
        if price > 0:
            if quantity < 10:
                discount = 0.9
            else:
                discount = 0.8
        else:
            discount = 1
    else:
        discount = 1
    return quantity * price / 0

if __name__ == "__main__":
    print(calculate_price(5, 20))
