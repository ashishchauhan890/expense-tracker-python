

def add_product(products):
   choice = 1 
    
   while ( choice == 1 ):
      product = {
        "id": int(input("Enter the Product id :-")) ,
        "name" : input("Enter product name :-"),
        "category" : input("Enter the product category :-"),
        "price" : int(input("Enter the Price :-₹")),
        "quantity" : int(input("Enter the Quantity :-"))
      }
      products.append(product)
      print("Product record stored Successfully.")
      choice = int(input("Choose 1 to Add another Product or Choose 2 to Go to Main Menu :- "))
   return products
    
def view_products(products):
   if not products:
      print("No Stock Available.")
   else:
      while True:
        
         print(
           f"{'ID':<5}"
           f"{'NAME':<25}"
           f"{'CATEGORY':<20}"
           f"{'PRICE':<8}"
           f"{'QUANITY':<15}"
           
           )
         print('-' * 70 )

         for product in products:
           print(
             f"{product.get('id'):<5}"
             f"{product.get('name'):<25}"
             f"{product.get('category'):<20}"
             f"{product.get('price'):<8}"
             f"{product.get('quantity'):<15}"
             
                )
           
         choice = int(input("Enter 1 to View Product Again or Enter 2 to GO TO MAIN MENU :-"))

         if choice == 1 :
            continue
         elif choice == 2 :
            break 
         else :
            print("Invalid Operation")


def search_product(products):
    
    while True:
        search = int(input("Enter the Product ID to search: "))

        found = False

        for product in products:
            if search == product["id"]:
                print("\n========== PRODUCT FOUND ==========")
                print(f"ID       : {product.get('id')}")
                print(f"Name     : {product.get('name')}")
                print(f"Category : {product.get('category')}")
                print(f"Price    : ₹{product.get('price')}")
                print(f"Quantity : {product.get('quantity')}")

                found = True
                break

        if not found:
            print("NO PRODUCT FOUND.")

        while True:
            choice = input(
                "Enter 1 to search again or 2 to go to the main menu :- "
            ) 

            if choice == "1":
                break

            elif choice == "2":
                return

            else:
                print("Invalid operation. Choose 1 or 2.")

def update_product(products):
    while True:
        get_product = int(input("Enter the Product ID to update: "))
        found = False

        for product in products:
            if get_product == product["id"]:
                found = True

                print("\n========== PRODUCT FOUND ==========")
                print(f"ID       : {product.get('id')}")
                print(f"Name     : {product.get('name')}")
                print(f"Category : {product.get('category')}")
                print(f"Price    : {product.get('price')}")
                print(f"Quantity : {product.get('quantity')}")

                while True:
                    print("\n--- WHAT TO UPDATE? ---")
                    print("1. Name")
                    print("2. Category")
                    print("3. Price")
                    print("4. Quantity")

                    update_choice = input("Choose the option to update: ")

                    if update_choice == "1":
                        new_name = input("Enter the updated name: ").strip()
                        if new_name:
                            product["name"] = new_name
                        else:
                            print("Name cannot be empty.")
                            continue

                    elif update_choice == "2":
                        new_category = input("Enter the updated category: ").strip()
                        if new_category:
                            product["category"] = new_category
                        else:
                            print("Category cannot be empty.")
                            continue

                    elif update_choice == "3":
                        try:
                            new_price = int(input("Enter the updated price: "))
                            if new_price < 0:
                                print("Price cannot be negative.")
                                continue
                            product["price"] = new_price
                        except ValueError:
                            print("Enter a valid numeric price.")
                            continue

                    elif update_choice == "4":
                        try:
                            new_quantity = int(input("Enter the updated quantity: "))
                            if new_quantity < 0:
                                print("Quantity cannot be negative.")
                                continue
                            product["quantity"] = new_quantity
                        except ValueError:
                            print("Enter a valid whole number for quantity.")
                            continue

                    else:
                        print("Invalid update option. Choose 1, 2, 3, or 4.")
                        continue

                    print("\nProduct updated successfully!")
                    print(f"ID       : {product.get('id')}")
                    print(f"Name     : {product.get('name')}")
                    print(f"Category : {product.get('category')}")
                    print(f"Price    : {product.get('price')}")
                    print(f"Quantity : {product.get('quantity')}")
                    break

                break

        if not found:
            print("Product not found. Please enter a valid ID.")

        while True:
            choice = input(
                "\nEnter 1 to update another product or 2 to return to the main menu: "
            )

            if choice == "1":
                break

            elif choice == "2":
                return products

            else:
                print("Invalid operation. Choose 1 or 2.")


def sell_product(products):
    while True:
        get_id = int(input("ENTER THE PRODUCT ID TO SELL :- "))
        found = False

        for product in products:
            if get_id == product["id"]:
                found = True
                print("\n========== PRODUCT FOUND ==========")
                print(f"ID       : {product.get('id')}")
                print(f"Name     : {product.get('name')}")
                print(f"Category : {product.get('category')}")
                print(f"Price    : {product.get('price')}")
                print(f"Quantity : {product.get('quantity')}")

                while True :
                    try:
                        sell_quantity = int(input("Enter the quantity to sell :- "))

                        if sell_quantity <= 0 :
                            print("QUANTITY MUST BE GREATER THAN ZERO")
                            continue

                        if sell_quantity > product["quantity"]:
                            print("NOT ENOUGH STOCK TO SELL.")
                            continue

                        break
                    except ValueError:
                        print("Enter a Valid Value.")
 
                product["quantity"] -= sell_quantity
                print("STOCKS SELL SUCCESSFULLY..")
                print(f"Quantity sold    : {sell_quantity}")
                print(f"Remaining stock : {product['quantity']}")
                break


                

            if not found:
                print("NO PRODUCT AVAILABLE TO SELL WITH THIS ID =",get_id)

        while True:
            choice = input("Enter 1 to again sell the products or Enter 2 to go to MAIN MENU.")

            if choice == "1":
                break

            if choice == "2":
                return products
            else:
                print("Enter a Valid Choice.")


def delete_product(products):
    while True:
        try:
          delete_id = int(input("Enter the product id to delete :- "))

        except ValueError:
            print("Enter the Valid ID. ")
            continue

        found = False
        for product in products:
            if delete_id == product["id"]:
                found = True
                print("\n========== PRODUCT FOUND ==========")
                print(f"ID       : {product.get('id')}")
                print(f"Name     : {product.get('name')}")
                print(f"Category : {product.get('category')}")
                print(f"Price    : {product.get('price')}")
                print(f"Quantity : {product.get('quantity')}")

                products.remove(product)
                print("PRODUCT DELETE SUCCESSFULLY....")
                print(products)
                break

        if not found:
            print("PRODUCT NOT FOUND")
            

        while True:
            choice = input("Enter 1 to delete another product or Enter 2 to go to MAIN MENU :- ")
            if choice == "1":
              break
            elif choice == "2":
              return
            else :
              print("Enter the Valid Choice to perform the operation. ")


            


                
                
    


            




   



         

      