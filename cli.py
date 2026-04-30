import time
from datetime import datetime, timedelta

# Get current date
current_date = datetime.now()

# Get current year, month, and day
year = current_date.year
month = current_date.month
day = current_date.day

while True:
    print(f"------------------------")
    print(f"Current date: {current_date.strftime('%Y-%m-%d')}")
    print(f"------------------------")
    print("How can I help you?")
    print()
    print("(1) Add")
    print("(2) Subtract")
    print("(3) Check your todo dates")
    print("(4) Today")
    print("(5) Jump to a specific date")
    print("(6) Exit")
    print()
    prompt: str = input("Your prompt: ")
    print("----------------------------------------------------------------")
    
    if prompt == '6':
        print("Exiting the calendar...")
        break

    elif prompt == '1':
        num_days: int = int(input("Enter the number of days to add: "))
        prev_date = current_date
        current_date += timedelta(days=num_days)
        print(f"Previous date: {prev_date.strftime('%Y-%m-%d')}\nNew date: {current_date.strftime('%Y-%m-%d')}")

    elif prompt == '2':
        num_days: int = int(input("Enter the number of days to subtract: "))
        prev_date = current_date
        current_date -= timedelta(days=num_days)
        print(f"Previous date: {prev_date.strftime('%Y-%m-%d')}\nNew date: {current_date.strftime('%Y-%m-%d')}")

    elif prompt == '3':
        print("Here are your tasks:")
        print((datetime.now() - timedelta(days=512)).strftime("%Y-%m-%d"))
        print((datetime.now() - timedelta(days=256)).strftime("%Y-%m-%d"))
        print(f"{datetime.now().strftime('%Y-%m-%d')}")

    elif prompt == '4':
        current_date = datetime.now()
        print(f"Today is {current_date.strftime('%Y-%m-%d')}")

    elif prompt == '5':
        date_input = input("Enter the date (YYYY-MM-DD): ")
        try:
            current_date = datetime.strptime(date_input, "%Y-%m-%d")
            print(f"Jumped to: {current_date.strftime('%Y-%m-%d')}")
        except ValueError:
            print("Invalid date format. Please use YYYY-MM-DD.")

    print("----------------------------------------------------------------")

print("Thank you for using the calendar!")