# Railway
Railway Fare and Reservation Calculator
Student Details
- Name: Juturi Varshitha
- Roll Number: N26V01A0407
- Branch:CSE
- Section:Section-5
- Case Study: Railway Fare and Reservation Calculator
1. Problem Statement
Calculating fares for multiple passengers requires considering journey distance, travel class, passenger age, reservation fees, and cancellation timing. This Python project calculates each passenger's fare, the total group fare, and an estimated cancellation penalty and refund.
2. Objectives
1. Calculate basic fare using progressive distance slabs.
2. Apply travel-class multipliers.
3. Apply age-based concessions.
4. Add reservation fees.
5. Calculate fares for multiple passengers.
6. Calculate cancellation penalties using departure time.
7. Display estimated refunds.
3. Assumptions
All rates and rules below are illustrative academic examples, not official railway tariffs or current Indian Railways rules.
Distance slabs
Distance portion	Rate
First 100 km	Rs. 1.20 per km
Next 400 km	Rs. 1.00 per km
Above 500 km	Rs. 0.80 per km


Each rate applies only to the distance portion within its slab.
Travel classes
Class	Multiplier	Reservation fee
Sleeper	1.00	Rs. 20
3AC	1.80	Rs. 40
2AC	2.50	Rs. 50
1AC	3.50	Rs. 60


Age concessions
Age	Concession
5–11 years	50%
12–59 years	0%
60 years and above	40%


Concession is applied to the class-adjusted fare. Reservation fees are added after concession and are not discounted. The sample rules do not specify a concession for children below 5.
Cancellation penalties
Time before departure	Penalty
48 hours or more	10%
12 hours to less than 48 hours	25%
Less than 12 hours	50%


The penalty is calculated on the total group fare. Estimated refund equals total fare minus penalty. These are example rules only.

Other assumptions:
- All passengers travel the same journey distance.
- Each passenger may choose a different class.
- The program estimates fares; it does not book or cancel real tickets.
- Currency is Indian rupees.
4. Algorithm
1. Start.
2. Read and validate journey distance.
3. Read passenger count.
4. For each passenger, read name, age, and travel class.
5. Calculate basic fare using progressive distance slabs.
6. Apply class multiplier.
7. Determine and subtract age concession.
8. Add reservation fee and store passenger fare.
9. Display passenger fares and group total.
10. Ask whether cancellation is required.
11. If yes, read hours before departure and select penalty percentage.
12. Calculate and display penalty and estimated refund.
13. Display conclusion and stop.
5. Flowchart
```mermaid
flowchart TD
    A([Start]) --> B[/Enter journey distance/]
    B --> C[/Enter passenger count/]
    C --> D[Initialize group total]
    D --> E{More passengers?}
    E -- Yes --> F[/Enter name and age/]
    F --> G[/Select travel class/]
    G --> H[Calculate progressive distance fare]
    H --> I[Apply class multiplier]
    I --> J[Calculate age concession]
    J --> K[Add reservation fee]
    K --> L[Store fare and update group total]
    L --> E
    E -- No --> M[Display fares and group total]
    M --> N{Cancellation required?}
    N -- Yes --> O[/Enter hours before departure/]
    O --> P[Determine penalty percentage]
    P --> Q[Calculate penalty and refund]
    Q --> R[Display cancellation estimate]
    N -- No --> S[Display conclusion]
    R --> S
    S --> T([Stop])
```
6. Pseudocode
START
    READ journey_distance
    READ passenger_count
    group_total = 0

    FOR each passenger
        READ name, age, selected_class
        remaining_distance = journey_distance
        basic_fare = 0

        FOR each distance_slab
            units_in_slab = applicable distance in slab
            basic_fare = basic_fare + units_in_slab * slab_rate
            remaining_distance = remaining_distance - units_in_slab
        END FOR

        class_fare = basic_fare * class_multiplier

        IF age is between 5 and 11
            concession_percent = 50
        ELSE IF age is 60 or above
            concession_percent = 40
        ELSE
            concession_percent = 0
        END IF

        passenger_total = class_fare - concession + reservation_fee
        group_total = group_total + passenger_total
        STORE passenger details
    END FOR

    DISPLAY passenger fares and group_total

    IF cancellation is requested
        READ hours_before_departure
        IF hours >= 48
            penalty_percent = 10
        ELSE IF hours >= 12
            penalty_percent = 25
        ELSE
            penalty_percent = 50
        END IF
        penalty = group_total * penalty_percent / 100
        refund = group_total - penalty
        DISPLAY penalty and refund
    END IF
STOP
7. Python Source Code
The complete program is in railway_fare_calculator.py.

Python concepts used:
- Variables, constants, and data types
- Input and output
- Arithmetic operators
- if, elif, and else
- for and while loops
- Lists and dictionaries
- Functions
- Exception handling (try and except)
- String formatting
No external packages are required.
8. How to Run
1. Install Python 3.
2. Open a terminal in the project folder.
3. Run:
python railway_fare_calculator.py
4. Enter journey distance and passenger count.
5. Enter each passenger's name, age, and class.
6. Choose whether to calculate cancellation.
9. Test Cases
All expected values use the sample assumptions in this README.
Test	Input	Expected result
1	100 km, age 30, Sleeper	Rs. 140.00
2	100 km, age 10, 3AC	Rs. 148.00
3	200 km, age 65, 2AC	Rs. 380.00
4	600 km, age 30, Sleeper	Rs. 620.00
5	Cancel Rs. 620 at 60 hours	Rs. 558.00 refund
6	Cancel Rs. 620 at 24 hours	Rs. 465.00 refund
7	Cancel Rs. 620 at 5 hours	Rs. 310.00 refund


Sample calculation: 200 km, 2AC, age 65
- First 100 km: 100 × Rs. 1.20 = Rs. 120
- Next 100 km: 100 × Rs. 1.00 = Rs. 100
- Basic fare = Rs. 220
- 2AC fare = Rs. 220 × 2.50 = Rs. 550
- Senior concession = 40% × Rs. 550 = Rs. 220
- Reservation fee = Rs. 50
- Total = Rs. 550 − Rs. 220 + Rs. 50 = Rs. 380
10. Sample Output
RAILWAY FARE AND RESERVATION CALCULATOR
Enter journey distance (km): 100
Enter number of passengers: 2

Passenger 1
Enter passenger name: Ravi
Enter passenger age: 30
Select class number: 1

Passenger 2
Enter passenger name: Meena
Enter passenger age: 10
Select class number: 2

RAILWAY FARE SUMMARY
Name              Age     Class    Class fare   Concession   Reservation       Total
Ravi               30   Sleeper       120.00           0%         20.00      140.00
Meena              10       3AC       216.00          50%         40.00      148.00

Total group fare: Rs. 288.00

Calculate cancellation estimate? (yes/no): yes
Hours remaining before departure: 60

CANCELLATION ESTIMATE
Penalty rate: 10.0%
Cancellation penalty: Rs. 28.80
Estimated refund: Rs. 259.20
11. Conclusion
The program calculates fares for multiple passengers using progressive distance slabs, travel-class multipliers, age-based concessions, and reservation fees. It also estimates cancellation penalties and refunds using configured time rules. The project demonstrates fundamental Python concepts in a practical fare-calculation application.
12. Repository Structure
Railway-Fare-Reservation-Calculator/
|
|-- railway_fare_calculator.py
|-- README.md
