import sys

def check_arg():
    if (len(sys.argv) != 2):
        sys.exit()


def parse_arg(arg):
    arg_list = arg.split(',')
    for i in range(len(arg_list)):
        arg_list[i] = arg_list[i].strip()
        arg_list[i] = arg_list[i].lower()
    return(arg_list)


def find_something(capital, state):
    print(capital, "is the capital of", state)


def all_in(arg):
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

    if (len(arg) == 0):
        return()

    for x, y in states.items():
        if (arg == x.lower()):
            tmp = y
            arg = x
            for x, y in capital_cities.items():
                if (tmp == x):
                    find_something(y, arg)
                    return()

    for x, y in capital_cities.items():
        if (arg == y.lower()):
            tmp = x
            arg = y
            for x, y in states.items():
                if (tmp == y):
                    find_something(arg, x)
                    return()

    print(arg, "is neither a capital city nor a state")


if __name__ == '__main__':
    check_arg()
    arg_list = parse_arg(sys.argv[1])
    for x in arg_list:
        all_in(x)
