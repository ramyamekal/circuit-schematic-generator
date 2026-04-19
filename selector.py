from components import components


def select_component(voltage, current, max_cost):

    valid_components = []

    for component in components:

        if component["output_voltage"] != voltage:
            continue

        if component["max_current"] < current:
            continue

        if component["cost"] > max_cost:
            continue

        valid_components.append(component)

    if not valid_components:
        return None

    best_component = min(
        valid_components,
        key=lambda c: c["cost"]
    )

    return best_component