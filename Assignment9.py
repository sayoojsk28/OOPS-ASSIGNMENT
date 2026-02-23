class Movie:
    def __init__(self, title, duration):
        self.title = title
        self.duration = duration

    def __str__(self):
        return f"{self.title} ({self.duration} min)"


class Theatre:
    def __init__(self, name, movie, total_seats):
        self.name = name
        self.movie = movie
        self.total_seats = total_seats
        self.booked_seats = []

    def show_available_seats(self):
        available = [seat for seat in range(1, self.total_seats + 1) if seat not in self.booked_seats]
        print(f"Available seats in {self.name} for '{self.movie.title}': {available}")

    def is_seat_available(self, seat_number):
        return seat_number not in self.booked_seats and 1 <= seat_number <= self.total_seats


class Booking:
    def __init__(self, theatre):
        self.theatre = theatre

    def book_seat(self, seat_number):
        if self.theatre.is_seat_available(seat_number):
            self.theatre.booked_seats.append(seat_number)
            print(f"Seat {seat_number} successfully booked for '{self.theatre.movie.title}'")
        else:
            print(f"Seat {seat_number} is not available.")

    def cancel_booking(self, seat_number):
        if seat_number in self.theatre.booked_seats:
            self.theatre.booked_seats.remove(seat_number)
            print(f"Booking for seat {seat_number} cancelled.")
        else:
            print(f"No booking found for seat {seat_number}.")


def main():
    movie1 = Movie("Inception", 148)
    theatre1 = Theatre("IMAX Cinema", movie1, total_seats=10)
    booking_system = Booking(theatre1)

    theatre1.show_available_seats()
    booking_system.book_seat(3)
    booking_system.book_seat(5)
    booking_system.book_seat(3)
    theatre1.show_available_seats()
    booking_system.cancel_booking(5)
    theatre1.show_available_seats()
    booking_system.cancel_booking(7)


if __name__ == "__main__":
    main()