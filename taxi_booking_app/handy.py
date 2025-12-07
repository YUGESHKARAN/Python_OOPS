class Taxis:
    def __init__(self,id, location= 'A'):
        self.taxi_id = id
        self.location = location
        self.free_time = 0
        self.total_earnings = 0
        self.trip =[]

    def assign_booking(self, booking, drop_time, fare):
        self.trip.append(booking)
        self.location = booking.drop_point
        self.total_earnings += fare
        self.free_time = drop_time

    def __repr__(self):
        return f"Taxi {self.taxi_id}, location: {self.location}, Earnings: {self.total_earnings}"
    

class Bookings:
    def __init__(self, cus_id, taxi_id, pickup_point, drop_point, fare, pickup_time):
        self.customer_id = cus_id
        self.taxi_id = taxi_id
        self.pickup_point = pickup_point
        self.drop_point = drop_point
        self.fare = fare
        self.pickup_time = pickup_time
    
    def __repr__(self):
        return f"Customer {self.customer_id}: Taxi {self.taxi_id} from {self.pickup_point} to {self.drop_point} at {self.pickup_time} "
        


class Constarint:

    @staticmethod
    def fare_calculation(p1, p2):
        distance = abs(ord(p1) - ord(p2)) * 15

        if distance <= 5:
            return 100
        
        return 100 + (distance-5) *10

    def __get_distance(p1,p2):
        return  abs(ord(p1) - ord(p2)) * 15
    
    @staticmethod
    def travel_time(p1,p2):

        return abs(ord(p1) - ord(p2)) * 1

    
    @staticmethod
    def taxi_availability(taxis, pick_point, pickup_time):
        free_taxis = [t for t in taxis if t.free_time <= pickup_time]
        if not free_taxis:
           
            return None
        
        free_taxis.sort(key=lambda t: (Constarint.__get_distance(pick_point, t.location), t.total_earnings))
        return free_taxis[0]


class TaxiSystem:
    def __init__(self, taxi_count):
        self.taxis = [Taxis(i+1) for i in range(taxi_count)]
        self.bookings = []

    def book_taxi(self, customer_id, pickup_pint, drop_point, pickup_time):

        taxi = Constarint.taxi_availability(self.taxis, pickup_pint,pickup_time )
        if not taxi:
            print("Booking Rejicted ❌")
            return None
        
    
        fare = Constarint.fare_calculation(pickup_pint,drop_point)
        travel_time = Constarint.travel_time(pickup_pint,drop_point)
        drop_time = travel_time + pickup_time

        booking = Bookings(customer_id, taxi.taxi_id, pickup_pint, drop_point, fare, pickup_time)
        taxi.assign_booking(booking, drop_time,fare)
        print(f"✅ Booking Confirmed: Taxi {taxi.taxi_id} allocated to customer {customer_id}")
        self.bookings.append(booking)
        return booking
    
    def get_taxi_details(self):
        print("\nTaxi details:")
        for taxi in self.taxis:
            print(taxi)
    def get_bookings_details(self):
        print("\nBooking Details:")
        for b in self.bookings:
            print(b)


taxi_system = TaxiSystem(4)
    
customer_1 = taxi_system.book_taxi(1, 'A','B',9)
customer_2 = taxi_system.book_taxi(2, 'A','B',9)
customer_3 = taxi_system.book_taxi(3, 'A','B',9)
customer_4 = taxi_system.book_taxi(4, 'A','B',9)
customer_5 = taxi_system.book_taxi(5, 'A','B',9)
customer_6 = taxi_system.book_taxi(6, 'A','B',9)
customer_7 = taxi_system.book_taxi(7, 'A','B',9)

taxi_system.get_taxi_details()
taxi_system.get_bookings_details()



