# Home Energy Monitor

## Project Overview

The Home Energy Monitor is a Python application developed to manage household appliances and calculate their daily energy consumption and electricity costs.

## Features

- Add new appliances.
- View all registered appliances.
- Search for an appliance.
- Update appliance usage hours.
- Calculate daily energy consumption in kWh.
- Calculate electricity costs.
- Display total household energy consumption and cost.
- Save appliance information using a CSV file.
- Load saved appliance information when the program starts.
- Validate user input.

## Technologies Used

- Python 3
- Visual Studio Code
- Git and GitHub
- CSV file storage

## Project Files

- `main.py` – Main program and menu.
- `appliances.py` – Appliance classes and methods.
- `appliances.csv` – Saved appliance information.
- `test_plan.txt` – Program testing records.

## How to Run

1. Open the project folder in Visual Studio Code.
2. Open the terminal.
3. Run the following command:

python3 main.py

## Energy Calculation

Energy consumption is calculated using:

Energy (kWh) = Power (W) × Hours Used ÷ 1000

The electricity cost is calculated using the rate configured in the program.