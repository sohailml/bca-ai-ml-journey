# ROAD TRIP COST CALCULATOR
# Task - Ek Python project banao jo road trip ke fuel expenses, total cost aur per-person expense calculate kare.

print(" *** WELCOME TO ROAD TRIP COST CALCULATOR *** \n")
one_way_distance = float(input("Enter one way distance in kilometer: "))
mileage = float(input("Enter mileage(Km/L) of your car: "))
fuel_price = float(input("Enter price of fule per liter: "))
number_of_passangers = int(input("Enter number of passangers: "))
toll_charge = float(input("Enter toll charge for one way trip: "))
food_expense_per_person = int(input("Enter food expenses per person: "))

round_trip_distance = one_way_distance*2
total_fuel_required = round_trip_distance/mileage
total_fuel_cost = total_fuel_required*fuel_price
total_toll = toll_charge*2
total_food_cost = food_expense_per_person*number_of_passangers
total_trip_cost = total_fuel_cost+total_toll+total_food_cost
cost_per_person = total_trip_cost/number_of_passangers

print("\n === THANK YOU SOO MUCHH FOR ENTERING THE DETAILS HERE IS YOUR RESULT === \n")
print("Total distance for round trip is:",round_trip_distance)
print("Total fuel required is:",total_fuel_required)
print("Now the cost for total fuel is:",total_fuel_cost)
print("Toll charge for round tip is:",total_toll)
print("Total cost for only food is:",total_food_cost)
print("Total trip cost is:",total_trip_cost)
print("Now here is final cost for per person =",cost_per_person)

print("\n THANK YOU FOR USING ROAD TRIP CALCULATOR ")