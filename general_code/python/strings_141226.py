raw = " alice, BOB ,  carol "

result = " | ".join(raw.title().replace(" ", "").split(","))
# one expression using title, replace, split and join

print(result)
# Expected: Alice | Bob | Carol