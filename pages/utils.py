def calculate_discount(price,discount):

    if price <=0 :
        raise ValueError("invalid price")
    if not 0<= discount <=100:
        raise ValueError("invalid discount")
    discount_amt = price * discount /100

    return price - discount_amt