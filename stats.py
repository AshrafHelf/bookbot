
def get_book_words(book_string : str) -> int:
     words=book_string.split()
     return len(words)

def get_character_count(book_string : str) -> dict:
     dict1={}
     for word in book_string:
          word=word.lower()
          if word in dict1:
            dict1[word]+=1
          else:
            dict1[word]=1
     return dict1


def sort_on(unsorted_tuple:tuple[str,int])->int:
    return unsorted_tuple[1]
    
         
def chars_dict_to_sorted_list(dict1 : dict) -> tuple[str,int]:
    list_toreturn=[]
    for word in dict1:
        list_toreturn.append((word,dict1[word]))

    return list_toreturn

def sort_list(unsorted_tuple : tuple[str,int]) -> None:
    sorted_list=[()]
    
    sorted_list=sorted(unsorted_tuple,reverse=True,key=sort_on)
    for key in sorted_list:
        if key[0].isalpha():
            print(f"{key[0]}: {key[1]}")
    return
    