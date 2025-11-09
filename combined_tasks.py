#tuple, dictionary and set practice
# Program: Motorcycle Profile (tuple, dict, set)
# Description:
#   This program demonstrates basic Python data structures.
#   It creates:
#     - a tuple (bike_info)
#     - a dictionary (playlist)
#     - a set (gear)
#   The program also uses user input, shows how to avoid duplicates,
#   and prints all data clearly using f-strings.
#"Yamaha YZF","600cc", 2024, "Black", "Sport"
import os
os.system('cls')


print("\tMotorcycle Info") 
brand = input("Brand: ") 
cc = int(input("Engine(cc): "))
year = int(input("Year: ")) 
Bike_info = (brand, cc, year) 
print(f"\nBrand: {brand}, Engine size: {cc}, Year: {year}")

print(" ")

print("\tPlaylist: ")
playlist = {
    "Linkin Park": "Given up", 
    "AG": "Eternal Sunshine", 
    "Imagine Dragons": "Dream"
    }
user = input("Singer: ")

if user in playlist:
    print (playlist[user])
    print(f"\nSinger: {user}, Song: {playlist[user]}")

print(" ")

print("\tGear")

gear = {"helmet", "boots", "jacket", "gloves", "helmet"}
print("\nAdd Gear: ")

gear.add(input())
print (f"Gear items: {gear}")
print(f"Number of items: {len(gear)}")


print("")
print(type(Bike_info))
print(type(playlist))
print(type(gear))
