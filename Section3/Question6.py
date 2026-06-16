City = ["Indore", "Bhopal", "Pune", "Gudgaw", "Tokiyo", "Rio-De-Jenero", "Mumbai", "Mandsaur"]

#print first 4
print("First For City : \n", City[0:4])

# print Last 4
print("Last For City : \n", City[-4:])

# Add New City at End
City.append("Gwalior")
print("City's with new one : \n", City)

#Remove Fist city
City.pop(0)
print("City's without first one : \n", City)

# Convert and Print List into Tuple
print(tuple(City))