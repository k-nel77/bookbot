from stats import get_word_count
from stats import get_char_count
from stats import sort_counts

def get_book_text(file_path):
    with open(file_path) as f:
        return f.read()


def main():
    print("============ BOOKBOT ============")
    print("Analyzing book found at books/frankenstein.txt...")
    book_text = get_book_text("books/frankenstein.txt")
    word_count = get_word_count(book_text)
    print("----------- Word Count ----------")
    print(f"Found {word_count} total words")
    char_count = get_char_count(book_text)
    sorted_char_list = sort_counts(char_count)
    print("--------- Character Count -------")
    for i in sorted_char_list:
        print(f"{i['char']}: {i['num']}")
    print("============= END ===============")


main()


