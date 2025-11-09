import random

subjects = [
    "Shahrukh",
    "Virat Kohli",
    "Prime Minister Modi",
    "A Mumbai Cat",
    "A Group of monkeys",
    "Auto Rickshaw driver from Delhi",
    "Anushka Sharma"
]

actions = [
    "launches",
    "cancels",
    "dances with",
    "eats",
    "declares war on",
    "orders",
    "fights with"
]

places_or_things = [
    "at red fort",
    "in Mumbai local",
    "a plate of samosa",
    "inside parliament",
    "at Ganga ghat",
    "during IPL match",
    "at India Gate"
]

while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    place_or_thing = random.choice(places_or_things)
    print(subject, action, place_or_thing)

    headline = f" BREAKING NEWS: {subject} {action} {place_or_thing}"
    print(headline)

    user_input = input("Do you want another headline? (y/n): ").strip().lower()
    if user_input == "no":
        break