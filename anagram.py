"""Find anagrams of a word in a collection of candidates."""


def anagram(word, word_list):
    """Return sorted, unique lowercase matches, excluding the word itself."""
    word = word.lower()
    letters = sorted(word)
    candidates = {entry.lower() for entry in word_list}
    return sorted(
        entry for entry in candidates
        if entry != word and len(entry) == len(word) and sorted(entry) == letters
    )


if __name__ == "__main__":
    print(anagram('dog', ['cat', 'dog', 'got', 'sheep', 'GOT', 'DOG', 'god']))
