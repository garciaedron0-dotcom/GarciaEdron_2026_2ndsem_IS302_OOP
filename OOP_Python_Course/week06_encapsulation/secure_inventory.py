class Product_EBG:
    def __init__(self_EBG, name_EBG, price_EBG, quantity_EBG):
        self_EBG.__name_EBG = name_EBG
        self_EBG.__price_EBG = price_EBG
        self_EBG.__quantity_EBG = quantity_EBG

    def get_product_info_EBG(self_EBG):
        print("Product:", self_EBG.__name_EBG)
        print("Price:", self_EBG.__price_EBG)
        print("Quantity:", self_EBG.__quantity_EBG)

    def update_quantity_EBG(self_EBG, new_quantity_EBG):
        if new_quantity_EBG >= 0:
            self_EBG.__quantity_EBG = new_quantity_EBG

    def update_price_EBG(self_EBG, new_price_EBG):
        if new_price_EBG > 0:
            self_EBG.__price_EBG = new_price_EBG

# Example usage
product_EBG = Product_EBG("Laptop", 45000, 10)
product_EBG.get_product_info_EBG()
