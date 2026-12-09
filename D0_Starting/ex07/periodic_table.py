def parse_file(filename):
    all_elements = {}

    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            name, properties = line.split("=")
            # name.strip()
            
            element = {}

            for prop in properties.split(","):
                key, value = prop.split(":")

                if key in ("position", "number"):
                    value = int(value)
                elif key == "molar":
                    value = float(value)
                element[key] = value.strip()
            
            all_elements[name] = element

    return (all_elements)

if __name__ == '__main__':
    elements = parse_file("periodic_table.txt")
    for x in elements:
        print(elements[x])