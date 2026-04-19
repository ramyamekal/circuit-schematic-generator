from selector import select_component


def run():

    print("Automatic Component Selector")
    print("----------------------------")

    voltage = int(input("Enter required voltage: "))
    current = float(input("Enter required current: "))
    max_cost = float(input("Enter maximum cost: "))

    result = select_component(
        voltage,
        current,
        max_cost
    )

    if result is None:
        print("No suitable component found")
    else:
        print("\nSelected Component:")
        print("Name:", result["name"])
        print("Voltage:", result["output_voltage"])
        print("Max Current:", result["max_current"])
        print("Cost:", result["cost"])


if __name__ == "__main__":
    run()