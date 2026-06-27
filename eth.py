transactions = []

balance = 0

n = int(input("How many transactions do you want to enter? "))

for i in range(n):
    print(f"\nTransaction {i+1}")

    t_type = input("Enter type (deposit/withdraw): ").lower()
    amount = int(input("Enter amount: "))
    date = input("Enter date (YYYY-MM-DD): ")

    if t_type not in ["deposit", "withdraw"]:
        print("Invalid type, skipping transaction")
        continue

    transactions.append({
        "type": t_type,
        "amount": amount,
        "date": date
    })


total_deposit = 0
total_withdraw = 0
monthly_report = {}

print("\n📊 PROCESSING TRANSACTIONS...\n")

for t in transactions:
    month = t["date"][:7]

    if t["type"] == "deposit":
        total_deposit += t["amount"]
        balance += t["amount"]

    elif t["type"] == "withdraw":
        total_withdraw += t["amount"]
        balance -= t["amount"]

    monthly_report[month] = monthly_report.get(month, 0) + t["amount"]

    print(f"{t['type'].upper()} | {t['amount']} | {t['date']} | Balance: {balance}")


# ---------------- FINAL REPORT ----------------
print("\n==============================")
print("      📊 FINAL REPORT")
print("==============================")

print("Total Deposit :", total_deposit)
print("Total Withdraw:", total_withdraw)
print("Final Balance :", balance)

print("\n📅 Monthly Activity Report:")
for month, amt in monthly_report.items():
    print(month, ":", amt)

# ---------------- INSIGHT ----------------
print("\n💡 INSIGHTS")

if balance > 0:
    print("You are in PROFIT 💰")
elif balance < 0:
    print("You are in LOSS ⚠️")
else:
    print("Balanced account ⚖️")