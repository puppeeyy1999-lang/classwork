meters = float(input("Enter length in meters: "))

km = meters / 1000
miles = meters / 1609.344
feet = meters * 3.28084

print(f"Kilometers: {km:.3f} km")
print(f"Miles: {miles:.3f} mi")
print(f"Feet: {feet:.3f} ft")



total_minutes = int(input("Enter minutes: "))

hours = total_minutes // 60
minutes = total_minutes % 60

print(f"{total_minutes} -> {hours} h {minutes} min")


kg = float(input("Enter weight in kg: "))

total_lbs = kg * 2.20462
pounds = int(total_lbs)
ounces = (total_lbs - pounds) * 16

print(f"{kg} kg = {pounds} lb {ounces:.2f} oz")

val = 2 ** 64

print(f"With thousands separator: {val:,}")
print(f"In scientific notation: {val:.2e}")


gb_limit = float(input("Monthly GB limit: "))
mb_per_day = float(input("MB used per day: "))

total_mb_limit = gb_limit * 1024
days_until_limit = total_mb_limit // mb_per_day
mb_left_over = total_mb_limit % mb_per_day
percentage_left = (mb_left_over / total_mb_limit) * 100

print(f"Days until limit: {days_until_limit}")
print(f"MB left over: {mb_left_over:.2f} MB ({percentage_left:.2f}%)")


birth_year = int(input("Enter your birth year: "))
current_year = 2026

approx_age_seconds = (current_year - birth_year) * 365 * 24 * 3600

print(f"Approximate age in seconds (with separators): {approx_age_seconds:,}")
print(f"In scientific notation: {approx_age_seconds:.3e}")


grams_for_4 = float(input("Grams for 4 servings: "))
desired_servings = float(input("Desired servings: "))

raw_grams = (grams_for_4 / 4) * desired_servings
scaled_grams = round(raw_grams / 5) * 5

print(f"Scaled grams: {scaled_grams} g")



value = float(input("Enter value: "))
km = value / 1000
miles = value / 1609.344
feet = value * 3.28084
kb = value / 1024
mb = value / (1024 ** 2)
hours = value / 3600
days = value / 86400

print("\nCategory\tUnit\tValue")
print("-" * 30)
print(f"Length\t\tKM\t{km:.2f}")
print(f"Length\t\tMiles\t{miles:.2f}")
print(f"Length\t\tFeet\t{feet:.2f}")
print(f"Data\t\tKB\t{kb:.2f}")
print(f"Data\t\tMB\t{mb:.4f}")
print(f"Time\t\tHours\t{hours:.2f}")
print(f"Time\t\tDays\t{days:.2f}")


list_a = [1, 2, 3]
list_b = list_a
list_b.append(4)

print(list_a)
num_str = "5"
multiplier = 3

print(num_str * multiplier)
val_1 = 14 // 4
val_2 = 14 % 4

print(val_1 + val_2)
a = True
b = False
c = False

if a or b and c:
    print("Alpha")
else:
    print("Beta")
for i in range(1, 6):
    if i % 2 == 0:
        continue
    print(i, end="")

