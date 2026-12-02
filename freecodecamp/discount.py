def apply_discount(price, discount):
    if not isinstance(price, (int, float)):
        return 'The price should be a number'
    elif not isinstance(discount, (int, float)):
        return 'The discount should be a number'
    elif price <= 0:
        return 'The price should be greater than 0'
    elif not 0 <= discount <= 100:
        return 'The discount should be between 0 and 100'
    else:
        discount_price = price * discount / 100
        final_price = price - discount_price
        return final_price

print(apply_discount(74.5, 20.0))
