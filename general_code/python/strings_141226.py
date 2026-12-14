raw = " alice, BOB ,  carol "

result = " | ".join(raw.title().replace(" ", "").split(","))
# one expression using title, replace, split and join

print(result)
# Expected: Alice | Bob | Carol



price = 3.14159
total = 1234567.891
name = "Chris"

a = "£" + str(round(price, 2))
b = ""
c = name + "     "

print(f"£{price:.3f}")
print(f"{total:,.2f}")
print(f"{name:<10}|")
# Expected:
# £3.14
# 1,234,567.89
# Chris     |