product_EBG = input("Enter product name: ")
price_EBG = input("Enter price: ")

with open("inventory.txt", "a") as file:
    file.write(product_EBG + "," + price_EBG + "\n")

print("Product saved successfully")
