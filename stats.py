from collections import Counter
def word_counter(text:str) -> int:
    """
    Docstring for word_counter
    
    :param text: This will accept the text from 
                the book as string and return the 
                number of words in the string.
    :type text: str
    """

    return len(text.split())

def char_counter(text:str) -> dict:


    count = {}

    for ch in text.lower():
        count[ch] = count.get(ch,0) + 1
    
    return count

def sort_on(item):
    return item["num"]

def char_dict_to_sorted_list(counts:dict) -> list:
    char_list = []

    for ch,count in counts.items():
        char_list.append({"char":ch,"num":count})

    char_list.sort(key=sort_on,reverse=True)

    return char_list