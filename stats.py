
def get_num_words(text):
    return len(text.split())

def lower_case(text):
    return text.lower()

def get_char_counts(text):
    chars = {}
    for letter in text:
        letter = letter.lower()
        if letter in chars:
            chars[letter] += 1
        else:
            chars[letter] = 1
    return chars


def sort_char_counts(char_counts: dict) -> list[dict]:
    # Convert the dict into a list of {"char": ..., "num": ...}
    chars_list = []
    for ch, count in char_counts.items():
        chars_list.append({"char": ch, "num": count})

    # Helper function for sorting (returns the "num" value)
    def sort_on(item: dict) -> int:
        return item["num"]

    # Sort in-place, highest "num" first
    chars_list.sort(key=sort_on, reverse=True)

    return chars_list








