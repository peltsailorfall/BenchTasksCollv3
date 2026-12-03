# Booking System Task
# Implemented task from junteng_dev branch

class BookingSystem:
    def __init__(self):
        self.bookings = []
    
    def book(self, item):
        self.bookings.append(item)
    
    def list_bookings(self):
        return self.bookings
