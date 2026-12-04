def get_book_text(path_to_file : str) -> str:
    with open(path_to_file) as f:
        file_contents=f.read()
    print(file_contents)
    return file_contents

"""def get_book_string(path_to_file : str) -> str:
    with open(path_to_file) as f:
            file_contents=f.read()
            return file_contents
"""    
def get_book_words(book_string : str) -> int:
     words=book_string.split()
     return len(words)



book_string=get_book_text("/home/ashrf/bookbot/books/frankenstein.txt")    
count = get_book_words(book_string)
print(f"Found {count} total words")
