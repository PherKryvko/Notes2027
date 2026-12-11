"""
Add one goal to Ana.
Append a new player Cal with 0 goals.
Print Ben's goals.
"""
players = [{"name": "Ana", "stats": {"goals": 2}}, {"name": "Ben", "stats": {"goals": 4}}]

players[0]["stats"]["goals"] += 1
players.append({"name": "Cal", "stats": {"goals": 0}})
print(players[1]["stats"]["goals"])