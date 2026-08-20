import subprocess
import sys

def run_test(scenario):
    result = subprocess.run(
        [sys.executable, "DigitalWallet.py", scenario],
        capture_output=True,
        text=True
    )
    return result.stdout

def test(number, name, scenario, expected):
    output = run_test(scenario)

    if expected in output:
        print(f"Test {number:02d} - {name:<30} : PASS")
        return True

    print(f"Test {number:02d} - {name:<30} : FAIL")
    print("Expected:", expected)
    print("Actual:", output.strip())
    return False

def main():

    tests = [
        ("Normal transaction", "normal",
         "Transaction successful."),

        ("Insufficient balance", "balance",
         "Insufficient balance."),

        ("Daily transaction limit", "limit",
         "Daily transaction limit exceeded."),

        ("Multiple failed PINs", "pin",
         "Multiple failed PIN attempts detected."),

        ("Suspicious transaction", "fraud",
         "Suspicious transaction flagged."),

        ("Duplicate transaction", "duplicate",
         "Duplicate transaction detected."),

        ("Negative amount", "negative",
         "Invalid amount."),

        ("Concurrent transaction", "concurrent",
         "Concurrent transaction handled."),

        ("Account creation", "account",
         "Account created successfully."),

        ("Transaction history", "history",
         "Transaction history available.")
    ]

    print("=" * 65)
    print("       DIGITAL WALLET QA TEST SUITE")
    print("=" * 65)

    passed = 0

    for number, (name, scenario, expected) in enumerate(tests, 1):
        if test(number, name, scenario, expected):
            passed += 1

    failed = len(tests) - passed

    print("=" * 65)
    print("                    QA SUMMARY")
    print("=" * 65)
    print(f"Total Tests : {len(tests)}")
    print(f"Passed      : {passed}")
    print(f"Failed      : {failed}")

    if failed == 0:
        print("OVERALL RESULT : ALL TESTS PASSED")
        sys.exit(0)
    else:
        print("OVERALL RESULT : SOME TESTS FAILED")
        sys.exit(1)

if __name__ == "__main__":
    main()