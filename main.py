from menu import show_menu 
from product import add_product,view_products,search_product,update_product,sell_product,delete_product

products = []
while True:
    choice = show_menu()

    if choice == 1 :
        print("ADD PRODUCT")
        products = add_product(products)

    elif choice == 2:
        print("VIEW PRODUCT")
        view_products(products)

    elif choice == 3:
        print("SEARCH PRODUCT")
        search_product(products)

    elif choice == 4:
        print("UPDATE STOCK")
        update_product(products)

    elif choice == 5:
        print("SELL PRODUCT")
        sell_product(products)

    elif choice == 6:
        print("DELETE PRODUCT")
        delete_product(products)

    elif choice == 7:
        print("LOW STOCK REPORT")

    elif choice == 8:
        print("INVENTORY VALUE")

    elif choice == 9:
        print("INVENTORY REPORT")

    elif choice == 10:
        print("EXIT FROM INVENTORY MANAGEMENT SYSTEM.")
        break

    else:
        print("INVALID OPERATION. CHOOSE CORRECT OPERATION")
        show_menu()



        
