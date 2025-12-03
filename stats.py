def get_word_count(text):
    words = text.split()
    return len(words)

def get_char_count(text):
    lower_text = text.lower()
    char_dict = {}
    for char in lower_text:
        if char.isalpha():
            char_dict[char] = char_dict.get(char, 0) + 1
    return char_dict

def sort_counts(char_dict):
    char_list = [{"char": char, "num": count} for char, count in char_dict.items()]
    char_list.sort(key=lambda item: item["num"], reverse=True)
    return char_list