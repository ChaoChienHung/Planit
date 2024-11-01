import time
from datetime import datetime, timedelta

# Get current date
current_date = datetime.now()

# Get current year, month, and day
year = current_date.year
month = current_date.month
day = current_date.day

# Calculate the date 64 days ago
first_todo_date = current_date - timedelta(days=224)
second_todo_date = current_date - timedelta(days=193)
third_todo_date = current_date - timedelta(days=128)

while True:
    print()
    print(f"Current date: {current_date.strftime('%Y-%m-%d')}")
    print("How can I help you?")
    print()
    print("(1) Add\n(2) Subtract \n(3) Check your todo dates\n(4) Today\n(5) Exit\n")
    prompt: str = input("Your prompt: ")
    print("--------------------------------")
    if prompt == '5':
        print("Exiting the program...")
        break
    elif prompt == '1':
        num_days: int = int(input("Enter the number of days to add: "))
        current_date += timedelta(days=num_days)
        print(f"New date: {current_date.strftime('%Y-%m-%d')}")
        time.sleep(3)
    
    elif prompt == '2':
        num_days: int = int(input("Enter the number of days to subtract: "))
        current_date -= timedelta(days=num_days)
        print(f"New date: {current_date.strftime('%Y-%m-%d')}")
        time.sleep(3)

    elif prompt == '3':
        print("Here are your tasks:")
        print(first_todo_date.strftime("%Y-%m-%d"))
        print(second_todo_date.strftime("%Y-%m-%d"))
        print(third_todo_date.strftime("%Y-%m-%d"))
        print(f"{datetime.now().strftime("%Y-%m-%d")}")
        time.sleep(3)

    elif prompt == '4':
        current_date = datetime.now()
        print(f"Today is {current_date.strftime('%Y-%m-%d')}")
        time.sleep(3)
        
    print("\n----------------------------------------------------------------")


print("Exited")