from stats import get_number_of_words_in_book, get_number_of_each_character, sort_dict, sort_on

def get_book_text(filepath):
    with open(filepath) as f:
        file_contents = f.read()
    return file_contents

def main():
    import sys
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book_text = get_book_text(sys.argv[1])

    print("============ BOOKBOT ============")
    print("Analyzing book found at books/frankenstein.txt...")
    print("----------- Word Count ----------")
    print("Found " + str(get_number_of_words_in_book(book_text)) + " total words")
    print("--------- Character Count -------")
    char_dict = get_number_of_each_character(book_text)
    sorted_list_of_dict = sort_dict(char_dict)
    for element in sorted_list_of_dict:
        print(element["char"] + ": " + str(element["num"]))
    print("============= END ===============")

main()