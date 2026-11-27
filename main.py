from appliances import CoolingAppliance, OtherAppliance

appliances = []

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

        except ValueError:
            print("Please enter numbers.")

    elif choice == "2":
        for appliance in appliances:
            energy = appliance.energy()
            print(f"{appliance.name}: {energy:.2f} kWh")
            print(f"Cost: Rs {energy * 6:.2f}")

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
                except ValueError as error:
                    print("Error:", error)
                break
        else:
            print("Appliance not found.")

    elif choice == "5":
        break

    else:
        print("Invalid choice.")