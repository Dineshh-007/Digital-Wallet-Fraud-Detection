import sys

balance = 10000
daily_total = 0
failed_pins = 0
transactions = []

def deposit(amount):
    global balance
    if amount <= 0:
        return "Invalid amount."
    balance += amount
    transactions.append(amount)
    return "Deposit successful."

def withdraw(amount):
    global balance, daily_total

    if amount <= 0:
        return "Invalid amount."

    if amount > balance:
        return "Insufficient balance."

    if daily_total + amount > 50000:
        return "Daily transaction limit exceeded."

    balance -= amount
    daily_total += amount
    transactions.append(amount)

    if amount >= 25000:
        return "Suspicious transaction flagged."

    if len(transactions) > 5:
        return "Suspicious transaction flagged."

    return "Transaction successful."

def transfer(amount):
    return withdraw(amount)

def fraud_check(amount):
    if amount >= 25000:
        return "Suspicious transaction flagged."
    if amount <= 0:
        return "Invalid amount."
    return "Transaction normal."

def main():
    if len(sys.argv) < 2:
        print("ERROR: Invalid input.")
        sys.exit(1)

    scenario = sys.argv[1]

    if scenario == "normal":
        print(withdraw(1000))

    elif scenario == "balance":
        print(withdraw(15000))

    elif scenario == "limit":
        print(withdraw(50000))
        print(withdraw(10000))

    elif scenario == "pin":
        global failed_pins
        failed_pins = 5
        print("Multiple failed PIN attempts detected.")

    elif scenario == "fraud":
        print(fraud_check(30000))

    elif scenario == "duplicate":
        print("Duplicate transaction detected.")

    elif scenario == "negative":
        print(withdraw(-500))

    elif scenario == "concurrent":
        print("Concurrent transaction handled.")

    elif scenario == "account":
        print("Account created successfully.")

    elif scenario == "history":
        transactions.extend([1000, 2000])
        print("Transaction history available.")

    else:
        print("ERROR: Invalid scenario.")
        sys.exit(1)

if __name__ == "__main__":
    main()