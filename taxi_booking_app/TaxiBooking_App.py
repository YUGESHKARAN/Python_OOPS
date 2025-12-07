class Taxi:
    def __init__(self, taxi_id, location='A'):
        self.taxi_id = taxi_id
        self.location = location
        # self.is_free = True
        self.free_time = 0  # time when taxi becomes available
        # self.number_of_trips = 0
        self.total_earning = 0
        
        self.trips = []  # list of completed bookings

    def assign_trip(self, booking, drop_time, fare):
        # self.is_free = False
        self.location = booking.drop_point
        self.free_time = drop_time
        # self.number_of_trips += 1
        self.total_earning += fare
        self.trips.append(booking)

    def __repr__(self):
        return f"Taxi {self.taxi_id} @ {self.location}, Earnings: ₹{self.total_earning}, number of trips: {len(self.trips)}, free time: {self.free_time}"


class Booking:
    def __init__(self, customer_id, pickup_point, drop_point, pickup_time, allocated_taxi_id, fare):
        self.customer_id = customer_id
        self.pickup_point = pickup_point
        self.drop_point = drop_point
        self.pickup_time = pickup_time
        self.allocated_taxi_id = allocated_taxi_id
        self.fare = fare

    def __repr__(self):
        return (f"Customer {self.customer_id}: Taxi {self.allocated_taxi_id} from "
                f"{self.pickup_point} to {self.drop_point} @ {self.pickup_time} Fare: ₹{self.fare}")

class FareCalculator:
    @staticmethod
    def calculate(pickup_point, drop_point):
        distance = abs(ord(drop_point) - ord(pickup_point)) * 15
        if distance <= 5:
            return 100
        else:
            return 100 + (distance - 5) * 10


class TaxiManager:
    def __init__(self, num_taxis=4):
        self.taxis = [Taxi(i + 1) for i in range(num_taxis)]
        self.bookings = []

    def get_distance(self, p1, p2):
        return abs(ord(p1) - ord(p2)) * 15

    def find_available_taxi(self, pickup_point, pickup_time):
        free_taxis = [t for t in self.taxis if t.free_time <= pickup_time]
        if not free_taxis:
            return None

        # Sort by (distance to pickup, total_earning)
        free_taxis.sort(key=lambda t: (self.get_distance(t.location, pickup_point), t.total_earning))
        return free_taxis[0]

    def book_taxi(self, customer_id, pickup_point, drop_point, pickup_time):
        taxi = self.find_available_taxi(pickup_point, pickup_time)
        if not taxi:
            print(f"Booking rejected for Customer {customer_id}")
            return None

        fare = FareCalculator.calculate(pickup_point, drop_point)
        travel_time = abs(ord(drop_point) - ord(pickup_point)) * 1  # 1 hr per segment
        drop_time = pickup_time + travel_time

        booking = Booking(customer_id, pickup_point, drop_point, pickup_time, taxi.taxi_id, fare)
        taxi.assign_trip(booking, drop_time, fare)
        self.bookings.append(booking)

        print(f"✅ Booking Confirmed — Taxi {taxi.taxi_id} assigned to Customer {customer_id}")
        return booking

    def show_taxi_details(self):
        for taxi in self.taxis:
            print(taxi)


manager = TaxiManager()

manager.book_taxi(1, 'A', 'C', 9)
manager.book_taxi(2, 'A', 'B', 9)
manager.book_taxi(3, 'B', 'D', 10)
manager.book_taxi(4, 'E', 'F', 12)
manager.book_taxi(5, 'C', 'F', 13)

# manager.book_taxi(1, 'A', 'C', 9)
# manager.book_taxi(2, 'A', 'C', 9)
# manager.book_taxi(3, 'A', 'C', 9)
# manager.book_taxi(4, 'A', 'C', 9)
# manager.book_taxi(5, 'A', 'C', 9)
# manager.book_taxi(6, 'A', 'C', 9)

print("\n🚖 Taxi Status:")
manager.show_taxi_details()

print("\n🧾 All Bookings:")
for b in manager.bookings:
    print(b)
