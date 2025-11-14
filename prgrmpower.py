# Simple dinner decision helper

# User inputs
time_available = int(input("How many minutes do you have? "))
food_type = input("What kind of food do you want? ").lower()
max_distance = float(input("How far are you willing to drive (in miles)? "))

# Quick logic
if time_available < 20:
    print(f"You don't have much time. Choose a quick option like a nearby {food_type} takeout within 1–2 miles.")
elif time_available < 40:
    if max_distance <= 5:
        print(f"You have enough time to grab {food_type} within {max_distance} miles.")
    else:
        print(f"You have limited time, so choose somewhere closer than {max_distance} miles.")
else:
    print(f"You have plenty of time — pick your favorite {food_type} place within {max_distance} miles and enjoy your meal!")
