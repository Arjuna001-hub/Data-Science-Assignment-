balls = "1 4 . W 6 wd 2 1 . 4 nb 1 . . W 6 1 lb2"

ball_list = balls.split()

score = 0
wickets = 0
legal_balls = 0
extras = 0
fours = 0
sixes = 0
dots = 0

for ball in ball_list:

    if ball == "wd":
        score += 1
        extras += 1
        continue

    elif ball == "nb":
        score += 1
        extras += 1
        continue

    elif ball == "W":
        wickets += 1
        legal_balls += 1
        continue

    elif ball == ".":
        dots += 1
        legal_balls += 1
        continue

    elif ball == "lb2":
        score += 2
        extras += 2
        legal_balls += 1
        continue

    runs = int(ball)

    score += runs
    legal_balls += 1

    if runs == 4:
        fours += 1

    elif runs == 6:
        sixes += 1

overs = legal_balls // 6
remaining = legal_balls % 6

run_rate = score / (legal_balls / 6)

boundary_runs = (fours * 4) + (sixes * 6)

percentage = (boundary_runs / score) * 100

print(f"Score: {score}/{wickets} in {overs}.{remaining} overs")
print(
    f"Extras {extras}, Fours {fours}, "
    f"Sixes {sixes}, Dot balls {dots}"
)
print(
    f"Run rate {run_rate:.2f}, Boundary runs "
    f"{boundary_runs} ({percentage:.1f}% of total)"
)