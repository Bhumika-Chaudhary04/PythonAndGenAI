from collections import Counter


def top_n_words(text, n):
    words = text.split()
    word_counts = Counter(words)
    return word_counts.most_common(n)


if __name__ == "__main__":
    print(top_n_words("great service great product", 2))
