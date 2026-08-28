#user input
name = input("enter driver name") .strip().capitalize()
speed = float(input("car speed km/h"))
color = input("Traffice light color (red/yellow/green): ").lower().strip()
seatbelt = input("Are you wearing a seatbelt, yes/no")
#calculation
fine = 0
if speed > 60:
    overspeed = speed - 60
    fine = overspeed * 10 
    print("speed violation: over limit")
# light conditions
if color == "red":
    print("STOP! Red line crosses")
    fine += 100
elif color == "yellow":
    if speed > 60:
       print("WARNING! Driving fast on yellow light!")  
       fine += 50  
    else: 
        print("slow down, light is yellow")
elif color == "green":
    print("GO! Light is green.")

else:
   print("Invalid light color entered!")    
#additonal safty
if seatbelt == "no":
    print("Safety Violation: No seatbelt ($30 fine applied)")
    fine +=60
# Bilkul end mein yeh line add kar do:
print("Total Fine: $", fine)
