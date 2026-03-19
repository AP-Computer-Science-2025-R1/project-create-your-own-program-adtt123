# Still editing float variation...
# Introduction
print("Welcome to the cost of Tile calculator! Made by Arshia Dutta for Mr. Valdezie")
print("--------------------------------------------------------------------------------")
print("INSTRUCTIONS:")
print("1. Please input valid whole numbers, not decimals or other characters.")
print("2. Enter amounts that are in dollars per square feet and feet, respectively.")
print("3. Use this calculator to escape your mathematical tile woes!")
print("--------------------------------------------------------------------------------")

print("From the 3 options given below, please select ONE.")
print("1. Calculate the cost of tile for a specified area.")
print("2. Calculate the number of tiles needed for a specific area.")
print("3. Calculate a total specific area.")


def number_of_tiles():
    area_of_tile=input("Please input the AREA of each tile (square feet): ")
    width=input("Please input the width of the area you'd like to calculate for (ft): ")
    length=input("Please input the length of the area you'd like to calculate for (ft): ")

    area_of_tilev = area_of_tile.isnumeric()
    widthv = width.isnumeric()
    lengthv = length.isnumeric()

    # Verify whether the inputs are valid numbers or not.
    if area_of_tilev and widthv and lengthv == True:
        # Convert the "string input" into an integer. The computer may identify the number but 
        # still takes the input as a raw string, this step ensures that it turns into an integer 
        # so that the specific operations can be performed using all of them.
        area_of_tilein = int(area_of_tile)
        widthin = float(width)
        lengthin = float(length)
        # Calculate the area and number of tiles
        totalarea = widthin * lengthin
        tilearea = area_of_tilein
        # Divide the total area by the area of each tile
        numberoftiles = totalarea / area_of_tilein
        print("The total area is", totalarea, "feet squared.")
        print("The total numbers of tiles needed is", numberoftiles)
    else:
        print("Please enter valid numbers. Try again!")


def cost_of_tile():
    # Ask the user for input (cost, length, width)
    cost=input("Please input the cost of tile per square feet that you want to calculate: ")
    width=input("Please input the width of the area you'd like to calculate for (ft): ")
    length=input("Please input the length of the area you'd like to calculate for (ft): ")
    # Verify whether the input is an integer or not. Returns a true or false value.
    costv = cost.isnumeric()
    widthv = width.isnumeric()
    lengthv = length.isnumeric()

    # Verify whether the inputs are valid numbers or not.
    if costv and widthv and lengthv == True:
    # Convert the "string input" into an integer. The computer may identify the number but 
    # still takes the input as a raw string, this step ensures that it turns into an integer 
    # so that the specific operations can be performed using all of them.
        costin = int(cost)
        widthin = int(width)
        lengthin = int(length)
        # Calculate the area and total cost
        area = widthin * lengthin
        total = costin * area
        print("The total area is", area, "feet squared.")
        print("The total cost is $", total)
    else:
        print("Please enter valid numbers. Try again!")


def total_area():
    # Ask the user for the width and length
    width=input("Please input the width of the area you'd like to calculate for (ft): ")
    length=input("Please input the length of the area you'd like to calculate for (ft): ")
    # Verify whether the input was a number or not
    widthv = width.isnumeric()
    lengthv = length.isnumeric()
    # If BOTH are numbers, then go on to execute the core program
    if widthv and lengthv == True:
        # Convert the input from strings to integers
        widthint = int(width)
        lengthin = int(length)
        # Calculate the area with the converted integers & print the area
        area = widthint * lengthin
        print("The total area from the values you had input is:", area, "sq. ft.")
    else:
        print("Please enter valid numbers.")

# Key function that asks the user for which option they want to execute.
def option():
    # Ask the user for an input (from the options)
    option=input("What would you like to do? (select a number): ")
    # Verify that the option is a number
    option_verify = option.isnumeric()
    # Only if the verification is true, then execute the specific defined functions under the respective options.
    if option_verify == True:
        option_int = int(option)
        if option_int == 1:
            cost_of_tile()
        elif option_int == 2:
            number_of_tiles()
        elif option_int == 3:
            total_area()
        else:
            print("Please enter a valid number from the list only.")
    else:
        print("Input a valid number from the list only.")

# Run the options function
option()