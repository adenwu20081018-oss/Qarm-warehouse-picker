"""
Warehouse Order Processing System

This script allows a user to interact with the Warehouse Order Processing System by creating an account, logging into their account, placing orders for items, and viewing their completed order.

The names `arm` and `scan_barcode` are supplied by the Q-Arm environment. To run without the hardware, use demo/run_demo.py.
"""
import bcrypt
import random
from time import sleep

## Functions for Sign Up Implementation
def sign_up():
    """
    Creates a new warehouse account with a unique userid and secure password and stores them in users.csv.

    Lead: Elizabeth Olurin
    Support: Daniel Destephanis
    """

    # Open users.csv. If users.csv cannot be found, create a new users.csv file.
    try:
        file = open("users.csv")
        file.close()
    except:
        file = open("users.csv", "w")
        file.close()

    # The following code only runs will checking for an existing user.
    while True:
        file = open("users.csv", "r")

        # Get the username and store it in userid
        userid = input("Enter warehouse account username: ")

        # Ask the user for their username again if they enter an empty string
        while userid == "":
            userid = input("Enter warehouse account username: ")

        existing_usernames = [line.split(",")[0] for line in file if line.strip()] # Iterate over every user in file and store the usernames in existing_usernames for non-empty lines

        # Tell user that their userid already exists if it matches a username in users.csv
        if userid in existing_usernames:
            print("Username already exists.")
        else:
            break # Break the loop if the username is valid

    file.close()

    print("Your password must be at least 6 characters and contain at least one uppercase letter, one lowercase letter, one digit, and one symbol from this set: !.@#$%^&*()_[].")

    # Get the user's password and store it in password.
    password = input("Enter your password: ")

    # Call password_check() on password to see if the user entered a valid password and store the return value in valid.
    valid = password_check(password)

    # Ask the user for their password as long as they enter a password that does not meet the strong password criteria.
    while valid == False:
        print("Your password must be at least 6 characters and contain at least one uppercase letter, one lowercase letter, one digit, and one symbol from this set: !.@#$%^&*()_[].")
        password = input("Enter your password: ")
        valid = password_check(password)

    # Encrypt password and store it in hash.
    hash = bcrypt.hashpw(password.encode('utf-8'),bcrypt.gensalt() ).decode('utf-8')

    # Append a new line to users.csv the user's id and their password in hash.
    with open("users.csv", "a") as file:
        file.write(f"{userid},{hash}\n")

    print("Your warehouse account was successfully created.")

def password_check(password):
    """
    Helper function for sign_up() that checks if password is valid based on the secure password criteria.

    Input: password = the user's password.

    Output: valid = a Boolean that is True if criteria are met or False if the criteria are not met.

    Lead: Elizabeth Olurin
    """

    # Initialize variables for each criteria of the strong password criteria
    length = False
    upper = False
    lower = False
    digit = False
    symbol = False
    valid = False

    # Set length to True if the length of password is greater than or equal to 6
    if len(password) >= 6:
        length = True

    # Iterate over each character in password.
    for c in password:
        if c.isupper():
            upper = True # Set upper to True if the character is uppercase.
        elif c.islower():
            lower = True # Set lower to True if the character is lowercase.
        elif c.isdigit():
            digit = True # Set digit to True if the character is a digit.
        elif c in "!.@#$%^&*()_[]":
            symbol = True # Set symbol to True if the character is a symbol in the set.

    # Set valid to True if all criteria are met.
    if length and upper and lower and digit and symbol:
        valid = True

    return valid

## Function to Log a User into an Existing Account

def authenticate():
    """
    Logs someone into an existing account.

    Lead: Nikola Marinkovic
    Support: Aden Wu
    """

    while True: #loops code until login successful
        userid = input("Enter UserID: ")
        user = find_userid(userid)

        if user is None:  # userid not in csv
            choice = input("User not found, creating new account.")
            new_user = sign_up()
            if new_user is not None: #true when the sign up worked and returned userid
                return new_user
            # if the result was none, the username already existed so loop starts over
        else:
            password = input("Enter Password: ")
            # compare the typed password to the encrypted one
            if bcrypt.checkpw(password.encode(), user[1].encode()): #true if the typed password matches the stored encrypted paswrod
                print("Login successful")
                return userid
            else: #password doesn't match
                print("Wrong password, login unsuccessful. Try again.")

def find_userid(userid):
    """
    Looks for the userid in csv file

    Lead: Nikola Marinkovic
    """
    file = open("users.csv", "a")  #creates the file if missing, keeps it if not
    file.close() #closes the file since it simply needs to exist

    file = open("users.csv", "r") #reads file

    user = None
    for line in file: #goes through line by line
        row = line.strip().split(",") #cuts the line into a lsit
        if row[0] == userid: #checks to see if the username in the row (row[0]) matches
            user = row
            break

    file.close()
    return user

## Function to Find Products
def lookup_products(products):
    """
    Reads all product names and prices from products.csv and
    stores them in a 2D list. Compares each product obtained
    from the scanner with the products stored in the list.
    If a product is not found, prints a warning and skips it.

    Input: takes in products, which is a string of product names separated by spaces.

    Output: returns founded_products, which is a 2D list containing the names
    and corresponding prices of all successfully matched products.

    Lead: Aden Wu
    Support: Lara Ozgul
    """
    #create an empty 2d list to store the products that were successfully found
    #with their corresponding prices
    founded_products = []

    #Create an empty list that stores all the items and prices that are available (2d list)
    all_products = []

    file = open("products.csv")

    #Add all the prices and items from CSV into a list
    for line in file:

        #remove white space and seperate name and prices with a comma
        row = line.strip().split(",")
        #the first element of the row is the product name
        name = row[0]
        #Second element is the price
        price = float(row[1])
        #Add all the items to the empty list containing the available items and prices
        all_products.append([name, price])

    file.close()

    scanned_products = products.split()

    #check through the list customer wants
    for product in scanned_products:
        product = product.strip() #remove any trailing or white space
        #assume product has not been found, and reset this variable after every search
        found = False

        #check through every item in the all_product list
        #if its true, we stop checking, and we add this product to the founded_product
        for row in all_products:
            if product == row[0]:
                founded_products.append(row)
                found = True
                break

        #if this item is not found, we print warning message and skip over this item
        if found == False:
            print("Warning:", product, "not found")

    # Return the list containing all successfully found products
    return founded_products

## Functions for Delivering Products to Drop-off Parcel
def pack_products(product_list):
    """
    Transports all the items in the customer's order to the drop-off parcel.

    Output: Q-Arm commands
    """

    name_list = [] # Create an empty list for the product names
    # Add the names of the products in product_list to name_list
    for item in product_list:
        name_list.append(item[0])

    # Iterate over every item in name_list
    for item in name_list:
        # Call the function corresponding to the product. If the product is not available, print a message to the user.
        if item == "Sponge":
            sponge()
            print("The sponge was packed.")
        elif item == "Bottle":
            bottle()
            print("The bottle was packed.")
        elif item == "Rook":
            rook()
            print("The rook was packed.")
        elif item == "D12":
            dice()
            print("The dice was packed.")
        elif item == "Bowl":
            bowl()
            print("The bowl was packed.")
        elif item == "WitchHat":
            witchhat()
            print("The witch hat was packed.")
        else:
            print("The item is not available.")

        arm.home()

def box():
    """
    Q-Arm commands to transport an item to the drop-off parcel.

    Output: Q-Arm commands
    """

    arm.rotate_shoulder(-20) # Lift the shoulder
    sleep(2)
    arm.home() # Return the Q-Arm to the home position
    sleep(2)
    arm.set_arm_position([0.002922035392462075, -0.304695597389376, 0.20470850847101857]) # Set the position of the Q-Arm to the packaging location.
    sleep(2)
    arm.rotate_gripper(100) # Open the gripper

def sponge():
    """
    Q-Arm commands to pick up the sponge.

    Output: Q-Arm commands
    """

    arm.rotate_gripper(100) # Open the gripper
    sleep(2)
    arm.set_arm_position([0.5285556038563087, 0.11234796180711928, 0.0680853654803969]) # Set the position of the Q-Arm to the sponge location.
    sleep(2)
    arm.rotate_gripper(-90) # Close grippers
    sleep(2)
    box() # Move product to packaging location and drop it.

def bottle():
    """
    Q-Arm commands to pick up the bottle.

    Output: Q-Arm commands
    """

    arm.rotate_gripper(100) # Open the gripper
    sleep(2)
    arm.set_arm_position([0.5306617143291734, 0.06092525723128453, 0.07847906366995172]) # Set the position of the Q-Arm to the bottle location.
    sleep(2)
    arm.rotate_gripper(-100) # Close grippers
    sleep(2)
    box() # Move product to packaging location and drop it.

def rook():
    """
    Q-Arm commands to pick up the rook.

    Output: Q-Arm commands
    """

    arm.rotate_gripper(100) # Open the gripper
    sleep(2)
    arm.set_arm_position([0.5340564184756255, -0.00040971625153745587, 0.06318110160739565]) # Set the position of the Q-Arm to the rook location.
    sleep(2)
    arm.rotate_gripper(-100) # Close grippers
    sleep(2)
    box() # Move product to packaging location and drop it.

def dice():
    """
    Q-Arm commands to pick up the dice.

    Output: Q-Arm commands
    """
    arm.rotate_gripper(100) # Open the gripper
    sleep(2)
    arm.set_arm_position([0.5179816282162201, -0.06592082464141044, 0.04424691790951241]) # Set the position of the Q-Arm to the dice location.
    sleep(2)
    arm.rotate_gripper(-120) # Close grippers
    sleep(2)
    box() # Move product to packaging location and drop it.

def witchhat():
    """
    Q-Arm commands to pick up the witch hat.

    Output: Q-Arm commands
    """

    arm.rotate_gripper(45) # Open the gripper
    sleep(2)
    arm.set_arm_position([0.5209398853879231, -0.11827058456681043, 0.05901575869910047]) # Set the position of the Q-Arm to the witch hat location.
    sleep(2)
    arm.rotate_gripper(-120) # Close grippers
    sleep(2)
    box() # Move product to packaging location and drop it.

def bowl():
    """
    Q-Arm commands to pick up the bowl.

    Output: Q-Arm commands
    """
    arm.rotate_gripper(100) # Open grippers
    sleep(2)
    arm.rotate_base(-19) # Rotate Q-Arm in the direction of the bowl
    sleep(2)
    arm.rotate_shoulder(47) # Lower shoulder towards the base of the bowl
    sleep(2)
    arm.home() # Return Q-Arm to home location to flip the bowl over
    sleep(2)
    arm.rotate_gripper(100) # Open grippers fully
    sleep(2)
    arm.rotate_base(-19) # Rotate Q-Arm in the direction of the bowl
    sleep(2)
    arm.rotate_shoulder(46) # Lower shoulder towards the base of the bowl
    sleep(2)
    arm.rotate_gripper(-60) # Close grippers
    sleep(2)
    box() # Move product to packaging location and drop it.

## Function to Complete the Customer's Order
def complete_order(userid, product_list):
    """
    Calculates and completes the user's order by getting the total price with the discount and tax, prints a receipt and then saves the order to orders.csv, and then counts the user's orders.

    Lead: Daniel DeStephanis
    Support: Nikola Marinkovic
    """
    subtotal = 0
    index = 0

    # Goes through each product and adds its price to subtotal
    while index < len(product_list):
        subtotal = subtotal + product_list[index][1]
        index = index + 1

    # Calculates discount, tax and total
    discount_percent = random.randint(5, 50)
    discount = subtotal * discount_percent / 100

    tax = (subtotal - discount) * 0.13
    total = subtotal - discount + tax

    print("\033[31m" + "=" * 40  + "\033[0m")
    print("ORDER RECEIPT")
    print("\033[32m" + "=" * 40 + "\033[0m")
    print("User:", userid)
    print("\033[31m" + "-" * 40 + "\033[0m")

    # Prints the product's name and price
    for product in product_list:
        print(f"{product[0]:<20} ${product[1]:>10.2f}")

    print("\033[31m" + "-" * 40 + "\033[0m")

    # Prints all the prices
    print(f"{'Subtotal':<20} ${subtotal:>10.2f}")
    print(f"{'Discount':<20} ${-discount:>10.2f}")
    print(f"{'Tax':<20} ${tax:>10.2f}")
    print("\033[32m" + "=" * 40 + "\033[0m")
    print(f"{'Total':<20} ${total:>10.2f}")
    print("\033[31m" + "=" * 40  + "\033[0m")

    file = open("orders.csv", "a") # Opens the file to add new order
    file.write(f"{userid},{total:.2f}") # Saves user id and final price

    # Adds each product name to same line
    for product in product_list:
        file.write(f",{product[0]}")

    file.write("\n") # Starts new line for next order
    file.close()

    count = 0

    file = open("orders.csv", "r") # Opens file to check past orders

    for line in file:
        order = line.strip().split(",") # Seperates the saved order using commmas

        if order[0] == userid: # Check if order belongs to the user
            count = count + 1

    file.close()

    print(f"You have placed {count} orders so far.")

## Function for Generating the Customer's Order History
def customer_summary(userid):
    """
    Creates a formatted order history for the customer.

    Input: userid = the customer's username

    Lead: Lara Ozgul
    Support: Elizabeth Olurin
    """

    # Open the csv file
    file = open('orders.csv', 'r')
    # Initalize variables to add up the total cost for all the orders
    total_cost = 0.0
    order_number = 0
    # Initialize empty lists to store the products and quantity of each in the forder
    product_orders = []
    product_qty = []

    for line in file:
        values = line.strip().split(",") #Makes individual columns
        order_id = values[0]
        if order_id == userid: #checks if userid matches
            order_number+=1
            total_cost = total_cost + float(values[1]) #if it does adds the total cost of orders
            for products in values[2:]:
                products = products.strip()

                if products in product_orders:
                    position = product_orders.index(products)
                    product_qty[position] += 1

                elif products not in product_orders:
                    product_orders.append(products)
                    product_qty.append(1)
    # Print that the user has no orders if order_number is 0, otherwise print the user's complete order history
    if order_number == 0:
        print("CUSTOMER HISTORY SUMMARY")
        print("================================")
        print(f'User_ID:{userid}')
        print("No orders")
    else:
        print("================================")
        print("CUSTOMER HISTORY SUMMARY")
        print("================================")
        print(f'User_ID:{userid}')
        print("")
        print(f'Total Orders:{order_number}')
        print("")
        print(f'Total cost:${total_cost:.2f}')
        print("-------------------------------------")
        print("Products \t\t\tQty")
        print("-------------------------------------")
        # Print the product and quantity for each item in the order
        for i in range(len(product_orders)):
            print (f'{product_orders[i]}\t\t{product_qty[i]}')
            print("")

    file.close()

## Main program
def main():
    """
    Runs the warehouse order processing system by logging the user into their account, placing orders for items, and allowing the user to view their completed order.
    """
    print("Welcome to the Warehouse Order Processing System.")

    # Call authenticate and store the output from the function in userid
    userid = authenticate()

    print(f"Hello, {userid}!")

    # Run the following code as long as the user want to continue making orders
    while True:
        products = scan_barcode() # Store the output of scan_barcode in the products variable

        price_list = lookup_products(products) # Call lookup_products and store the output in price_list

        pack_products(price_list) # Call pack_products on price_list.

        complete_order(userid, price_list) # Call complete_order using userid and price_list as parameters

        option = input("Are you finished with your order (Y/N)? ").upper() # Ask the user if they would like to finish their order and store their output in option

        # Keep asking the user if they would like to finish their order until they give a valid input
        while option != "Y" and option != "N":
            print("The input entered is not a valid option. Please try again.")
            option = input("Are you finished with your order (Y/N)? ").upper()

        # End the ordering process when the user enters "Y"
        if option == "Y":
            break

    customer_summary(userid) # Call customer_summary using userid to receive the final order history.

main()
