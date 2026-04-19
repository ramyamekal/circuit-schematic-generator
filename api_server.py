from fastapi import FastAPI
from schematic_generator import suggest_circuit, draw_circuit

app = FastAPI()


@app.get("/")
def home():
    return {
        "message": "Simple Schematic Suggestion API is running"
    }


@app.get("/generate")
def generate_circuit(device: str, voltage: int):

    circuit = suggest_circuit(device, voltage)

    if not circuit:
        return {
            "error": "Unsupported device"
        }

    draw_circuit(circuit)

    return {
        "device": device,
        "voltage": voltage,
        "circuit": circuit,
        "image": "generated_circuit.png"
    }