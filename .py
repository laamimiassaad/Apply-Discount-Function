price = input("Enter the price :")
discount = input("Enter the discount :")

def apply_discount(price, discount):
    if isinstance(price, (int, float)) == False :
        return "The price should be a number"
    else :
        pass
    if isinstance(discount, (int, float)) == False :
        return "The discount should be a number"
    else :
        pass
    if price <= 0 :
        return "The price should be greater than 0" 
    else :
        pass
    if discount < 0 or discount > 100 :
        return "The discount should be between 0 and 100"
    
    discount_amount = (price / 100) *  discount
    final_price = price - discount_amount

    return final_price

final_price = apply_discount(float(price), float(discount))
print(f"The final price after applying the discount is : {final_price}")

