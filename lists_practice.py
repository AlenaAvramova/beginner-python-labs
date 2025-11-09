#Create a list called colors that contains three color names.
#Then:Change the first color to "black".
#Add one more color to the end of the list.
#Print the final list.
import os
os.system('cls')

Colors = ["Pink", "Blue", "Red"]
Colors[0] =("Black")
Colors.append("White")

print(f"The final lsit is {Colors}")

print(type(Colors))