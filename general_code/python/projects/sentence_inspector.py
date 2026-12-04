"""
s = "Hello world"
print(s[0] + s[-1])

What prints, and how would you fix it so 
the first and last characters are shown separately?
"""
s = " eee23 "

print(f"{s[0]} & {s[-1]}")

"""
Sentence Inspector, Q4: what happens if 
the input is "" or " "? 
How would you guard against it?
"""
s = " "
if s.strip() == "":
    print("if 0 too, index error")
    
"""
Sentence Inspector, Q1: walk through the design: 
what goes in, what it computes, and what it prints. 
What one change would make it easier to unit-test?
"""


def inspect(sentence: str) -> dict:
    if sentence.strip() == "":
        raise ValueError("Sentence must not be empty")
    
    dict_ = {}
    
    #length
    dict_["length"] = len(sentence)
    
    #first char
    dict_["char_1st"] = sentence[0]
    
    #last char
    dict_["char_last"] = sentence[-1]
    
    #reversed
    dict_["reversed"] = sentence[::-1]
    
    #words
    words = sentence.split()
    dict_["words"] = words
    
    #word_count
    dict_["word_count"] = len(words)
    
    return dict_

print(f"{inspect("hello world").values()} \n")    
    
    