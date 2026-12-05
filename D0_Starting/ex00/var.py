def print_value_type(var):
    print(var, " has a type ", type(var))


def my_var():
    a = 42
    print_value_type(a)

    b = "42"
    print_value_type(b)

    c = "quarante-deux"
    print_value_type(c)

    d = 42.0
    print_value_type(d)

    e = True
    print_value_type(e)

    f = [42]
    print_value_type(f)

    g = {42: 42}
    print_value_type(g)

    h = (42,)
    print_value_type(h)

    i = set()
    print_value_type(i)
    

if __name__ == '__main__':
    my_var()
