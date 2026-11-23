reviews = [
    ("Momo Magic", 5,
     "Delicious momo and friendly staff, very clean place"),

    ("Momo Magic", 4,
     "Tasty food but slow service"),

    ("Thakali Kitchen", 2,
     "Food was cold and the place was dirty"),

    ("Thakali Kitchen", 3,
     "Good dal bhat but expensive and slow"),

    ("Lakeside Cafe", 5,
     "Amazing view, delicious coffee, friendly owner")
]

positive = {
    "delicious", "friendly", "clean",
    "tasty", "good", "amazing"
}

negative = {
    "slow", "cold", "dirty",
    "expensive", "rude"
}

# Store ratings of each place
place_ratings = {}

# Store opinion word frequency
word_counts = {}

for place, rating, review in reviews:

    # Clean review text
    clean_text = review.lower().replace(",", "")

    words = clean_text.split()

    # Find positive and negative words
    review_words = set(words)

    pos_words = review_words & positive
    neg_words = review_words & negative

    pos = len(pos_words)
    neg = len(neg_words)

    # Determine review mood
    if pos > neg:
        mood = "Positive"

    elif pos < neg:
        mood = "Negative"

    else:
        mood = "Mixed"

    print(
        f"{place:<16} {rating}* "
        f"pos={pos} neg={neg} -> {mood}"
    )

    # Store ratings by restaurant
    if place not in place_ratings:
        place_ratings[place] = []

    place_ratings[place].append(rating)

    # Count opinion words
    for word in words:

        if word in positive or word in negative:

            word_counts[word] = word_counts.get(word, 0) + 1

# Calculate average ratings
print("\nAverage ratings:")

for place, ratings in place_ratings.items():

    average = sum(ratings) / len(ratings)

    print(f"{place:<16} {average:.1f}")

# Find top 3 opinion words
top_words = sorted(
    word_counts.items(),
    key=lambda x: (-x[1], x[0])
)

print("\nTop 3 opinion words:")

for word, count in top_words[:3]:

    print(f"{word}: {count}")