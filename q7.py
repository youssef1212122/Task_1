sentences = ["I love Python", "Map and Lambda are powerful"]

word_lengths = list(
    map(
        lambda sentence: list(map(lambda word: len(word), sentence.split())),
        sentences
    )
)

print(word_lengths)