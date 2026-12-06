import csv
import os

from appliances import CoolingAppliance, OtherAppliance

appliances = []
def save_appliances():
    with open("appliances.csv", "w", newline="") as file:
        writer = csv.writer(file)

        for appliance in appliances:
            writer.writerow([
                appliance.name,
                appliance.get_power(),
                appliance.get_hours(),
                appliance.category()
            ])
def calculate_total_energy(appliance_list):
    total = 0

    for appliance in appliance_list:
        total += appliance.energy()

    return total
def load_appliances():
    if os.path.exists("appliances.csv"):
        with open("appliances.csv", "r", newline="") as file:
            reader = csv.reader(file)

            for row in reader:
                try:
                    if len(row) != 4:
                        continue

                    name = row[0]
                    power = float(row[1])
                    hours = float(row[2])
                    category = row[3]

                    if category == "Cooling":
                        appliance = CoolingAppliance(name, power, hours)
                    elif category == "Other":
                        appliance = OtherAppliance(name, power, hours)
                    else:
                        continue

                    appliances.append(appliance)

                except ValueError:
                    print("Invalid CSV record skipped.")
load_appliances()               

while True:
    print("\nHOME ENERGY MONITOR")
    print("1. Add appliance")
    print("2. View appliances")
    print("3. Search appliances")
    print("4. Update appliance")
    print("5. Exit")

    choice = input("Choose: ")

    if choice == "1":
        name = input("Appliance name: ")

        try:
            power = float(input("Power in watts: "))
            hours = float(input("Hours per day: "))

            if power <= 0 or not 0 <= hours <= 24:
                print("Invalid power or hours.")
                continue

            kind = input("Cooling or other: ").lower()

            if kind == "cooling":
                appliance = CoolingAppliance(name, power, hours)
            elif kind == "other":
                appliance = OtherAppliance(name, power, hours)
            else:
                print("Invalid category.")
                continue

            appliances.append(appliance)
            print("Appliance added.")

        except ValueError as error:
            print("Error:", error)

    elif choice == "2":

        if not appliances:
            print("No appliances available.")

        for appliance in appliances:
            energy = appliance.energy()
            cost = energy * 6

            print(f"{appliance.name}: {energy:.2f} kWh")
            print(f"Cost: Rs {cost:.2f}")

        total_energy = calculate_total_energy(appliances)
        total_cost = total_energy * 6

        print("-----------------------")
        print(f"Total energy: {total_energy:.2f} kWh")
        print(f"Total cost: Rs {total_cost:.2f}")


    elif choice == "3":
        search = input("Enter appliance name: ").strip().lower()

        found = False

        for appliance in appliances:
            if appliance.name.lower() == search:
                print(f"Found: {appliance.name}")
                print(f"Energy: {appliance.energy():.2f} kWh")
                found = True

        if not found:
            print("Appliance not found.")


    elif choice == "4":
        name = input("Enter appliance name: ").strip().lower()

        for appliance in appliances:
            if appliance.name.lower() == name:
                try:
                    hours = float(input("New hours per day: "))
                    appliance.update_hours(hours)
                    print("Appliance updated.")
                    save_appliances()
            
                except ValueError as error:
                    print("Error:", error)
                break
        else:
            print("Appliance not found.")


    elif choice == "5":
        save_appliances()
        print("Appliances saved successfully.")
        break


    else:
        print("Invalid choice.")