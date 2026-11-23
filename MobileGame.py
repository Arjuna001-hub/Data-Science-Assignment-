matches = [
    ("W", 10, 1, 5, "Layla"),
    ("W", 3, 2, 4, "Tigreal"),
    ("L", 2, 6, 3, "Layla"),
    ("W", 8, 0, 6, "Gusion"),
    ("W", 5, 2, 9, "Layla"),
    ("W", 1, 3, 12, "Tigreal"),
    ("L", 4, 5, 2, "Gusion"),
    ("W", 7, 2, 8, "Layla")
]

total_wins = 0
current_streak = 0
longest_streak = 0

hero_kda = {}

for result, kills, deaths, assists, hero in matches:

    if result == "W":
        total_wins += 1
        current_streak += 1

        longest_streak = max(
            longest_streak, current_streak
        )

    else:
        current_streak = 0

    if deaths == 0:
        kda = kills + assists
    else:
        kda = (kills + assists) / deaths

    if hero not in hero_kda:
        hero_kda[hero] = []

    hero_kda[hero].append(kda)

win_rate = (total_wins / len(matches)) * 100

print(
    f"Win rate: {win_rate:.1f}%  "
    f"Longest win streak: {longest_streak}"
)

for hero, kdas in hero_kda.items():

    average = sum(kdas) / len(kdas)

    print(
        f"{hero:<8} games {len(kdas)}, "
        f"avg KDA {average:.2f}"
    )

most_played = max(hero_kda, key=lambda h: len(hero_kda[h]))

print("Most played hero:", most_played)