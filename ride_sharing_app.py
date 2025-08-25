# Base fare
fare = 100

# Example input (you can change these)
age = int(input(" enter your age "))
with_parent = False
hour = 23   # 24-hour clock
is_vip = True

# Step 1: Check eligibility
if age < 15:
    print("Not allowed to ride")
elif age >= 15 and age <= 17 and not with_parent:
    print("Not allowed to ride alone (need parent)")
else:
    # Step 2: Start with base fare
    final_fare = fare

    # Step 3: Time rules
    if hour >= 6 and hour <= 9:      # morning rush
        final_fare = final_fare + (0.2 * final_fare)
    elif hour >= 22 or hour <= 4:    # night hours
        final_fare = final_fare + (0.5 * final_fare)

    # Step 4: Age rules
    if age >= 15 and age <= 17 and with_parent:
        final_fare = final_fare * 0.5   # 50% off
    elif age >= 65:
        final_fare = final_fare * 0.7   # 30% off

    # Step 5: VIP discount
    if is_vip:
        final_fare = final_fare * 0.8   # 20% off

    # Step 6: Print result
    print("Eligible to ride")
    print("Final fare = $", round(final_fare, 2))
