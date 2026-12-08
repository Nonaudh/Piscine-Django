import sys

def check_arg():
    if (len(sys.argv) != 2):
        sys.exit()

def state(arg):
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

    for x, y in capital_cities.items():
        if (arg == y):
            arg = x
            for x, y in states.items():
                if (arg == y):
                    print(x)
                    sys.exit()

    print("Unknown capital")


if __name__ == '__main__':
    check_arg()
    state(sys.argv[1])
