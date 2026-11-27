"""Railway Fare and Reservation Calculator (illustrative academic tariff)."""
DISTANCE_SLABS = [(100, 1.20), (400, 1.00), (None, 0.80)]
TRAVEL_CLASSES = {
    "Sleeper": {"multiplier": 1.0, "reservation_fee": 20.0},
    "3AC": {"multiplier": 1.8, "reservation_fee": 40.0},
    "2AC": {"multiplier": 2.5, "reservation_fee": 50.0},
    "1AC": {"multiplier": 3.5, "reservation_fee": 60.0}
}
CHILD_MIN_AGE, CHILD_MAX_AGE, CHILD_CONCESSION_PERCENT = 5, 11, 50.0
SENIOR_MIN_AGE, SENIOR_CONCESSION_PERCENT = 60, 40.0
CANCELLATION_RULES = [(48, 10.0), (12, 25.0), (0, 50.0)]


def get_non_negative_number(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value >= 0:
                return value
            print("Enter zero or a positive number.")
        except ValueError:
            print("Invalid input. Enter a number.")


def get_positive_integer(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value > 0:
                return value
            print("Enter a whole number greater than zero.")
        except ValueError:
            print("Invalid input. Enter a whole number.")


def calculate_distance_fare(distance):
    remaining, fare = distance, 0.0
    for limit, rate in DISTANCE_SLABS:
        if remaining <= 0:
            break
        portion = remaining if limit is None else min(remaining, limit)
        fare += portion * rate
        remaining -= portion
    return fare


def get_concession_percent(age):
    if CHILD_MIN_AGE <= age <= CHILD_MAX_AGE:
        return CHILD_CONCESSION_PERCENT
    if age >= SENIOR_MIN_AGE:
        return SENIOR_CONCESSION_PERCENT
    return 0.0


def calculate_passenger_fare(distance, age, travel_class):
    basic = calculate_distance_fare(distance)
    class_info = TRAVEL_CLASSES[travel_class]
    class_fare = basic * class_info["multiplier"]
    concession_percent = get_concession_percent(age)
    concession = class_fare * concession_percent / 100
    reservation = class_info["reservation_fee"]
    total = class_fare - concession + reservation
    return {
        "basic_fare": basic,
        "class_fare": class_fare,
        "concession_percent": concession_percent,
        "concession_amount": concession,
        "reservation_fee": reservation,
        "total_fare": total
    }


def get_cancellation_percent(hours):
    for minimum_hours, percent in CANCELLATION_RULES:
        if hours >= minimum_hours:
            return percent
    return CANCELLATION_RULES[-1][1]


def calculate_cancellation(total_fare, hours):
    percent = get_cancellation_percent(hours)
    penalty = total_fare * percent / 100
    return {"penalty_percent": percent, "penalty": penalty,
            "refund": total_fare - penalty}


def choose_travel_class():
    names = list(TRAVEL_CLASSES.keys())
    while True:
        print("\nAvailable classes:")
        for index, name in enumerate(names, start=1):
            print(f"{index}. {name}")
        choice = input("Select class number: ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(names):
            return names[int(choice) - 1]
        print("Invalid selection. Choose a listed class.")
