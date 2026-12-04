def get_book_text(path_to_file : str) -> None:
    with open(path_to_file) as f:
        file_contents=f.read()
    print(file_contents)

get_book_text("/home/ashrf/bookbot/books/frankenstein.txt")