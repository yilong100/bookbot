def get_number_of_words_in_book(book_text):
    number_of_words = len(book_text.split())
    return number_of_words

def get_number_of_each_character(book_text):
    char_dict = {}
    for char in book_text:
        char = char.lower()
        if char not in char_dict.keys():
            char_dict[char] = 1
        else:
            char_dict[char] += 1
    
    return char_dict

def sort_on(items):
    return items["num"]

def sort_dict(char_dict):
    sorted_list_of_char_dict = []
    for key in char_dict.keys():
        if key.isalpha():
            temp_dict = {}
            temp_dict["char"] = key
            temp_dict["num"] = char_dict[key]
            sorted_list_of_char_dict.append(temp_dict)
    
    sorted_list_of_char_dict.sort(reverse=True, key=sort_on)
    return sorted_list_of_char_dict


