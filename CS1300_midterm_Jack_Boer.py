#Requesting user input  
distance = float(input("Enter Distance: ")) 
unit = input("Enter Unit (km/mi): ")
#Determinging proper path 
if unit == "km" or unit == "KM" or unit == "Km":
    distanceMi  = distance * .621371
    print (f"{distanceMi:.2f} Mi")    
elif unit == "mi" or unit == "MI" or unit == "Mi":
    distanceKm = distance * 1.60934
    print (f"{distanceKm:.2f} Km")
else: print("Invalid Unit")