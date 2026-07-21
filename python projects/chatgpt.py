from datetime import date

# Get today's date
today = date.today()

# User input
b_day = int(input("Enter your birth day (1-31): "))
b_month = int(input("Enter your birth month (1-12): "))
b_year = int(input("Enter your birth year (e.g. 2000): "))

# Create birth date object
birth_date = date(b_year, b_month, b_day)

# Check if the birth date is in the future
if birth_date > today:
    print("Birth date cannot be in the future.")
else:
    # Initial calculation
    years = today.year - birth_date.year
    months = today.month - birth_date.month
    days = today.day - birth_date.day

    # Adjust if needed
    if days < 0:
        months -= 1
        # Get number of days in previous month
        from calendar import monthrange
        prev_month = today.month - 1 or 12
        prev_year = today.year if today.month != 1 else today.year - 1
        days += monthrange(prev_year, prev_month)[1]

    if months < 0:
        years -= 1
        months += 12

    # Output result
    print(f"\n🎉 You are {years} years, {months} months, and {days} days old.")
