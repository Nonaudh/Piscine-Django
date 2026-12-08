import sys

def check_arg():
    if (len(sys.argv) != 2):
        sys.exit()

def capital_city(arg):
    states = {
    "Oregon" : "OR",
    "Alabama" : "AL",
    "New Jersey": "NJ",
    "Colorado" : "CO"
    }
    capital_cities = {
    "OR": "Salem",
    "AL": "Montgomery",
    "NJ": "Trenton",
    "CO": "Denver"
    }

    if (arg in states and states.get(arg) in capital_cities):
        x = capital_cities.get(states.get(arg))
        print(x)
        
    else:
        print("Unknown state")


if __name__ == '__main__':
    check_arg()
    capital_city(sys.argv[1])
