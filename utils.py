def get_ai_advice(electricity, water, gas, transport):
    advice = []
    if electricity > 5:
        advice.append(f"Reduce electricity by {electricity*0.1:.2f} kWh")
    if water > 50:
        advice.append(f"Save water by {water*0.1:.2f} Liters")
    if gas > 2:
        advice.append(f"Reduce gas usage by {gas*0.1:.2f} units")
    if transport == "car":
        advice.append("Consider using bike or public transport")

    if not advice:
        advice.append("Your usage is good today! Keep it up 🌱")

    return " | ".join(advice)
