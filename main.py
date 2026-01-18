from stats import word_counter
from stats import char_counter
from stats import char_dict_to_sorted_list
from stats import sort_on
import sys

def get_book_text(file_path):
    with open(file_path) as f:
        file_contents = f.read()
        return file_contents


def main():
    print("============ BOOKBOT ============")
    # file_path = "books/frankenstein.txt"
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    file_path = sys.argv[1]
    print(f"Analyzing book found at {file_path}...")
    content = get_book_text(file_path)
    # print(content)
    print("----------- Word Count ----------")
    print(f"Found {word_counter(content)} total words")
    counts = char_counter(content)
    
    sorted_dict_list = char_dict_to_sorted_list(counts)

    print("--------- Character Count -------")
    for item in sorted_dict_list:
        if item["char"].isalpha():
            print(f"{item['char']}: {item['num']}")
        

            

                




main()

