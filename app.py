print("Welcome to my Python program!")
print("Hello, World!")
try:
    sales = int(input("How many sales did you get today? ")) #this will prompt the user to enter a number and convert it to an integer
except ValueError:#If the user enters something that is not a number, this will catch the error
    print("Please enter a valid number.")
    exit()
weekly_sales = sales * 7 #This will calculate the sales for a week. Moreover, it multiplies the daily sales by 7
print(f"After a week, you have made {weekly_sales} sales this week.")#This will print out the total sales for the week, and this uses an f-string to format the output
print("Thank you for using my program!")