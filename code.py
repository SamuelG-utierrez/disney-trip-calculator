#disney trip calculator babyyyyy
print("welcome to the disneyland trip calculator")
print("this program will calculate a trip to disneyland and it's approximate cost")

#basic info
name = input("what is your name?")
num_people = int(input("how many people are going are going to disneyland?"))
num_days = int(input("how many days are you going to be staying?"))
num_hotel = int(input("how many nights will you stay at the hotel"))

#ticket price
if(num_days==3):
    ticket_price=535
elif(num_days==4):
    ticket_price=600
elif(num_days==5):
    ticket_price=655
total_ticket_price = ticket_price * num_people
#food cost
food_cost_per_person = int(input("how much do you think you will spend on food per person?"))
total_food_cost = food_cost_per_person * num_people *num_days
#souvenir cost
souviner_price_per_person = int(input("how much do you think you will spend on souviners per person?"))
total_souviner_price = souviner_price_per_person * num_people
#hotel cost
hotel_rooms_needed = int(input("how many hotel rooms will you need?"))
hotel_room_cost = int(input("how much does one hotel room cost per night?"))
total_hotel_cost = hotel_rooms_needed * hotel_room_cost * num_hotel


#driving costs
one_way_distance = int(input("how many miles away is disneyland from where you live?"))
MPG = int(input("what is your cars Miles Per Gallon?"))
round_trip_distance = one_way_distance * 2
# as of 8/28/26, the avg gas price in cali is $5.56469/gal for regular
#asks for gas price and convert into float
gas_price = float(input("what is the current price of gas per gallon?"))
#find how many gallons are needed and the total gas cost
gallons_needed = round_trip_distance / MPG
total_gas_cost = gallons_needed * gas_price

#parking cost
cost_parking = int(input("how much does parking cost per day at Disneyland?"))
total_parking_cost = cost_parking * num_days
#final costs
final_trip_cost = total_hotel_cost + total_ticket_price + total_food_cost + total_souviner_price + total_gas_cost + total_parking_cost
cost_per_person = final_trip_cost / num_people
cost_per_day = final_trip_cost / num_days

trip_budget = int(input("what is your budget for this trip?"))
budget_difference = trip_budget - final_trip_cost

#tests
"""print("hotel cost: $" + str(hotel_cost))
print("ticket cost: $" + str(total_ticket_price))
print("food cost: $" + str(total_food_cost))
print("souviner cost: $" + str(total_souviner_price))
"""

#disneyland trip report
print("------DISNEYLAND TRIP REPORT------")
print("traveller name: " + name)
print("number of people: " + str(num_people))
print("disneyland trip length: " + str(num_days) + " days")
print("number of hotel nights: " + str(num_hotel))
#park hopper tickets 
print("------PARK HOPPER TICKETS------")
print("price per person: $" + f"{ticket_price:.2f}")
print("total ticket cost: $" + f"{total_ticket_price:.2f}")
#food and souviners
print("------FOOD & SOUVENIRS------")
print("total food cost: $" + f"{total_food_cost:.2f}")
print("total souvenirs cost: $" + f"{total_souviner_price:.2f}")
#hotel stuff
print("------HOTEL COSTS------")
print("total hotel cost: $" + f"{total_hotel_cost:.2f}")
#driving and parking
print("------DRIVING COSTS------")
print("one way distance: " + str(one_way_distance) + " miles")
print("round trip distance: " + str(round_trip_distance) + " miles")
print("miles per gallon: " + str(MPG))
print("gas price per gallon: $" + f"{gas_price:.2f}")
print("gallons needed: " + f"{gallons_needed:.2f}")
print("total gas cost: $" + f"{total_gas_cost:.2f}")
print("parking cost per day: $" + f"{cost_parking:.2f}")
print("total parking cost: $" + f"{total_parking_cost:.2f}")

#final
print("------FINAL COSTS------")
print("final disneyland cost: $" + f"{final_trip_cost:.2f}")
print("cost per person: $" + f"{cost_per_person:.2f}")
print("cost per day: $" + f"{cost_per_day:.2f}")
#budgets
print("------BUDGET------")
print("trip budget: $" + f"{trip_budget:.2f}")
print("budget difference: $" + f"{budget_difference:.2f}")
print("thank you for using the disneyland trip calculator!")
print("have a magical trip!")