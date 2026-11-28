def calculate_energy(mass, velocity):
    return 0.5 * mass * velocity ** 2


def get_energy_safety_message(energy, command):
    if energy > 10000:
        return f"DANGER! The energy is too high for the {command} with {energy:.2f} J!"
    elif energy >= 7000:
        return f"MODERATE! The {command} is carrying a moderate load with {energy:.2f} J!"
    else:
        return f"SAFE! The {command} is within normal limits with {energy:.2f} J!"


def summarize_session(history):
    if not history:
        print("No calculation were made during this session.")
        return
    total_energy = 0
    max_entry = history[0]
    for entry in history:
        total_energy += entry['energy']
        if entry['energy'] > max_entry['energy']:
            max_entry = entry
    average_energy = total_energy / len(history)
    print("---Session Statistics--")
    print(f"Total items tested: {len(history)}")
    print(f"Average energy: {average_energy:.2f}")
    print(f"Highest energy: {max_entry['item']}: {max_entry['energy']:.2f}")


history = []

while True:
    command = input(
        "Enter the name of the item (or type Quit to exit program): ").strip()
    if command.lower() == 'quit':
        print("--- Energy Calculation History ---")
        with open("energy_history.txt", "a") as file:
            for entry in history:
                line = f"{entry['item']}: {entry['energy']:.2f} {entry['status']}"
                print(line)
                file.write(line + "\n")
        print("Energy calculation history has been saved to energy_history.txt.")
        summarize_session(history)
        break

    try:
        mass = float(input("Enter the mass of the item: "))
        velocity = float(input("Enter the velocity of the item: "))
        if mass < 0 or velocity < 0:
            print("Mass and velocity must be non-negative values.")
            continue
    except ValueError:
        print("Invalid input. Please enter numeric values for mass and velocity.")
        continue

    energy = calculate_energy(mass, velocity)
    status = get_energy_safety_message(energy, command)

    record = {
        "item": command,
        "energy": energy,
        "status": status
    }
    history.append(record)
    print(f"{command}: {energy:.2f} -> {status}")
