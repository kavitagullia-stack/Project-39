# Accept total working days from the user
total_days = int(input("Enter total number of working days: "))

# Accept total absent days from the user
absent_days = int(input("Enter total number of absent days: "))

# Calculate present days
present_days = total_days - absent_days

# Calculate attendance percentage
percentage = (present_days / total_days) * 100

# Display the percentage
print("Attendance Percentage:", percentage, "%")

# Check eligibility for exam
if percentage < 75:
    print("You are NOT eligible to sit in the exam.")
else:
    print("You are eligible to sit in the exam.")
