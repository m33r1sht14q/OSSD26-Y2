players = [
    ("Aria", 88, True),
    ("Kael", 95, False),
    ("Zane", 91, True),
    ("Mira", 76, True),
    ("Lyra", 99, True),
    ("Dax", 84, True)
]

# 1. Keep only active players, and put score FIRST so Python sorts by score automatically
active = [(score, name) for name, score, is_active in players if is_active]

# 2. Sort from highest to lowest and keep the top 3
active.sort(reverse=True)
top_3 = active[:3]

# 3. Format each player into the final string
result = []
for i in range(len(top_3)):
    score, name = top_3[i]
    result.append(f"Rank {i + 1}: {name} ({score})")

print(result)
