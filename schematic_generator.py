from graphviz import Digraph


def suggest_circuit(device, voltage):
    """
    Suggest simple circuit design
    """

    if device.lower() == "led":

        circuit = [
            ("Battery", f"{voltage}V"),
            ("Resistor", "330 Ohm"),
            ("LED", "Indicator"),
            ("Ground", "")
        ]

        return circuit

    if device.lower() == "motor":

        circuit = [
            ("Battery", f"{voltage}V"),
            ("Switch", ""),
            ("Motor", ""),
            ("Ground", "")
        ]

        return circuit

    return None


def draw_circuit(circuit):

    dot = Digraph()

    for component, value in circuit:

        label = component

        if value:
            label += f"\n{value}"

        dot.node(component, label)

    for i in range(len(circuit) - 1):

        dot.edge(
            circuit[i][0],
            circuit[i + 1][0]
        )

    dot.render(
        "generated_circuit",
        format="png",
        cleanup=True
    )

    print("Circuit diagram generated!")


def main():

    print("Schematic Suggestion Engine")

    device = input("Enter device (LED or Motor): ")
    voltage = int(input("Enter voltage: "))

    circuit = suggest_circuit(device, voltage)

    if not circuit:

        print("No circuit available")
        return

    print("\nSuggested Circuit:")

    for component in circuit:

        print(component)

    draw_circuit(circuit)


if __name__ == "__main__":
    main()