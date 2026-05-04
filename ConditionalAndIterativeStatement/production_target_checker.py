daily_production_units = [120, 95, 110, 80]
target = 100

for day_number, units in enumerate(daily_production_units, start=1):
    if units < target:
        print(f"Day {day_number}: {units} units (below target)")
