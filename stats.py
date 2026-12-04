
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
            dict1[word]=0
     return dict1

         
