import sys
from stats import get_num_words, get_char_counts, sort_char_counts


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book_path = sys.argv[1]

    text = get_book_text(book_path)
    num_words = get_num_words(text)
    char_counts = get_char_counts(text)
    sorted_chars = sort_char_counts(char_counts)

    print_report(book_path, num_words, sorted_chars)


def print_report(book_path, num_words, sorted_chars):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")

    for item in sorted_chars:
        char = item["char"]
        if not char.isalpha():
            continue
        print(f"{char}: {item['num']}")

    print("============= END ===============")


def get_book_text(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


main()