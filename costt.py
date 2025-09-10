def hotelcost(nights):
   hcost=2000*nights
   return hcost

def planeRide(place):

    if place == "London":
        cost = 20000
    elif place == "Paris":
        cost = 15000
    elif place == "Jammu & Kashmir":
        cost == 5000
    return cost

def finalcost(place,nights,extramoney):
 return   hotelcost(nights) + planeRide(place) + extramoney
    
 
print("The cost of your plane ride is",planeRide("London"))
print("The cost of your hotelstay is",hotelcost(10))

print("The total sum of the money spent will be",finalcost("London",10,1000))