principal = float(input("Principal: "))
rate = float(input("Anuual Intest Rate (%): "))
years = int(input("Years: "))
balance = principal
count = int(0)
while not count == years:
    balance = balance * (1 + rate/100)
    count = int(count) + 1
    print(f"{balance:.2f}")

print(f"{balance - principal:.2f}")