
class Booking:
    def __init__(self,cust_id,taxi_id,pickup_point, drop_point, pickup_time,far):
        self.cust_id = cust_id
        self.taxi_id = taxi_id  
        self.pickup_point = pickup_point
        self.drop_point = drop_point
        self.pickup_time = pickup_time
        self.far = far

    def detail(self):
        return f"Customer: {self.cust_id} Taxi: {self.taxi_id} From: {self.pickup_point} To: {self.drop_point} Pickup Time: {self.pickup_time} Fare: {self.far}"



class Taxi:
    def __init__(self, id, current_location='A'):
        self.id = id
        self.current_location = current_location
        self.free_time = 0
        self.is_free = True
        self.earnings = 0
        self.trip = []
    
    def assign_booking(self, booking, drop_point, drop_time, fare):
        self.current_location = drop_point
        self.free_time = drop_time
        self.is_free = False
        self.earnings += fare
        self.trip.append(booking)

    def __repr__(self):
        return f"Taxi {self.id} - Location: {self.current_location}, Free Time: {self.free_time}, Earnings: {self.earnings}"    
    
class FareCalculator:
    @staticmethod
    def calculate(pickup_point, drop_point):
        distance = abs(ord(pickup_point)-ord(drop_point)) *15

        if distance <=5 :
            fare = 100
        else:
            fare = 100 + (distance -5) * 10
        
        return fare


# class Customer:
#     def __init__(self,id, pickup, drop, time):
        
#         self.id = id
#         self.pickup = pickup
#         self.drop = drop
#         self.time = time

class TaxiBookingSystem:
    def __init__(self,total_taxis=4):
        
        self.taxis = [Taxi(i+1)   for i in range(total_taxis)]
        self.bookings=[]

    def get_distance(self,p1, p2):
        return abs(ord(p1)-ord(p2))*15
    
    def find_available_taxi(self,pickup_point, pickup_time):
        free_taxis = [t for t in self.taxis if t.free_time <= pickup_time]
        

        if not free_taxis:
            return None
        
        free_taxis.sort(key=lambda t: (self.get_distance(t.current_location, pickup_point), t.earnings))
        return free_taxis[0]


    def book_taxi(self,customer_id, pickup_point, drop_point, pickup_time):
        taxi = self.find_available_taxi(pickup_point, pickup_time)

        if not taxi:
            return None
        
        fare = FareCalculator.calculate(pickup_point, drop_point)
        travel_time = abs(ord(drop_point) - ord(pickup_point)) * 1  # 1 hr per segment
        drop_time = pickup_time + travel_time

        booking = Booking(customer_id, taxi.id, pickup_point, drop_point, pickup_time, fare)
        self.bookings.append(booking)
        taxi.assign_booking(booking, drop_point, drop_time, fare)
        return booking

    def get_taxi_details(self):
        for taxi in self.taxis:
            print(taxi)
            # for trip in taxi.trip:
            #     print("   ", trip.detail())

    


taxi_system = TaxiBookingSystem()

customer1 = taxi_system.book_taxi(1, 'A', 'D', 9)
# print(customer1.detail())
customer2 = taxi_system.book_taxi(2, 'A', 'B', 9)
customer3 = taxi_system.book_taxi(3, 'B', 'D', 10)
customer4 = taxi_system.book_taxi(4, 'E', 'F', 12)
customer5 = taxi_system.book_taxi(5, 'C', 'F', 13)

custmers = [customer1, customer2, customer3, customer4, customer5]
for customer in custmers:
    if customer:
        print(customer.detail())
        

taxi_system.get_taxi_details()


   