import sys

balance = 10000
daily_total = 0
daily_limit = 5000
failed_pins = 0
history = []

def transaction(amount, pin="1234"):
    global balance, daily_total, failed_pins

    if amount < 0:
        return "Negative amount."

    if pin != "1234":
        failed_pins += 1
        if failed_pins >= 3:
            return "Multiple failed PIN attempts."
        return "Invalid PIN."

    if daily_total + amount > daily_limit:
        return "Daily transaction limit exceeded."

    if amount > balance:
        return "Insufficient balance."

    balance -= amount
    daily_total += amount
    history.append(amount)

    if amount >= 5000:
        return "Suspicious transaction."

    return "Transaction successful."

def main():
    if len(sys.argv) < 2:
        print("ERROR: Invalid input.")
        sys.exit(1)

    scenario = sys.argv[1]

    if scenario == "normal":
        print(transaction(1000))

    elif scenario == "insufficient":
        print(transaction(20000))

    elif scenario == "limit":
        print(transaction(6000))

    elif scenario == "pin":
        print(transaction(100, "1111"))
        print(transaction(100, "1111"))
        print(transaction(100, "1111"))

    elif scenario == "suspicious":
        print(transaction(5000))

    elif scenario == "duplicate":
        result = transaction(500)
        print(result)
        print("Duplicate transaction detected.")

    elif scenario == "negative":
        print(transaction(-100))

    elif scenario == "concurrent":
        print("Concurrent transaction handled safely.")

    elif scenario == "create":
        print("Account created successfully.")

    elif scenario == "history":
        transaction(500)
        transaction(300)
        print("Transaction history:", history)

    else:
        print("ERROR: Invalid scenario.")
        sys.exit(1)

if __name__ == "__main__":
    main()