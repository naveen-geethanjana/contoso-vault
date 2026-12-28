# Stations on the coastal railway line and distance (in km) from Fort.
COASTAL_LINE: list[dict] = [
    {"name": "Fort", "km": 0},
    {"name": "Wellawatte", "km": 7},
    {"name": "Mount Lavinia", "km": 12},
    {"name": "Moratuwa", "km": 18},
    {"name": "Panadura", "km": 27},
    {"name": "Kalutara South", "km": 42},
    {"name": "Aluthgama", "km": 62},
    {"name": "Galle", "km": 116}
]

# Distance limits for each fare band.
BAND_ONE_KM: int = 10
BAND_TWO_KM: int = 40

# Calculate the distance between two stations.
def distance(line: list[dict], start: str, end: str) -> int:
    start_station: int = 0
    end_station: int = 0

    # Starting and ending stations in the railway line.
    for station in line:
        if station["name"] == start:
            start_station: int = station["km"]
        if station["name"] == end:
            end_station: int = station["km"]
    km: int = abs(start_station - end_station)
    return km

# Calculate the train fare based on the travelling distance.
def fare(km: int) -> int:
    if km <= BAND_ONE_KM:
        return 50
    elif km <= BAND_TWO_KM:
        return 100
    else:
        return 200

# Stations reachable from the starting station within the given budget.    
def reachable(line: list[dict], start: str, budget: int) -> list[str]:
    stops: list[str] = []
    for station in line:
            names = station["name"]
            price: int = fare(distance(line, start, names))
            if price <= budget and names != start:
                stops.append(names)
    return stops

if __name__ == "__main__":

    # Get the passenger's starting and ending stations.
    start: str = input("From: ")
    end: str = input("To: ")

    # Distance between the selected stations.
    gap: int = distance(COASTAL_LINE, start, end)
    print(f"Distance: {gap} km")

    # Fare for the selected journey.
    expense: int = fare(gap)
    print(f"Fare: Rs {expense}")

    #Passenger's budget
    budget: int = int(input("Budget: "))

    # Reachable stations
    stations: list[str] = reachable(COASTAL_LINE, start, budget)
    if stations:
        print(f"Reachable: {", ".join(stations)}")
    else:
        print("Nothing in budget.")