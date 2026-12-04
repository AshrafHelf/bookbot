import sys
from stats import get_book_words,get_character_count,chars_dict_to_sorted_list,sort_list

def get_book_text(path_to_file : str) -> str:
    with open(path_to_file) as f:
        file_contents=f.read()
    
    return file_contents

"""def get_book_string(path_to_file : str) -> str:
    with open(path_to_file) as f:
            file_contents=f.read()
            return file_contents
"""    

if len(sys.argv)!= 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)

print("============ BOOKBOT ============")
print(f"Analyzing book found at {sys.argv[1]}")
print("--------- Character Count -------")

book_string=get_book_text(sys.argv[1])    
count = get_book_words(book_string)
print(f"Found {count} total words")
character_count_dict= get_character_count(book_string)
print("--------- Character Count -------")

sorted_tuple=chars_dict_to_sorted_list(character_count_dict)

sort_list(sorted_tuple)
print("============= END ===============")