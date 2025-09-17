
favourite_quote = input("enter your favourite quote here: ")
file_name = input("enter the name of file you want to save the quote: ")


with open(file_name, "x") as file:
    file.write(favourite_quote)
