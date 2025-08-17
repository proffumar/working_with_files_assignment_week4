
#Entering the file name
filename = input("Enter the name of the file you want to read: ")

try:

    with open(filename, "r") as file:
        content = file.read()  

    # To Upper case
    modified_content = content.upper()

    # new fle to be created
    new_filename = "modified_" + filename   
    with open(new_filename, "w") as new_file:
        new_file.write(modified_content)    
    # Step 5: Let the user know it worked
    print(f"Exellent! Modified content saved as '{new_filename}'.")

# Step 6: Handle common errors
except FileNotFoundError:
    print("Error: The file was not found. Please check the name and try again.")
except PermissionError:
    print("Error: You don’t have permission to read this file.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
