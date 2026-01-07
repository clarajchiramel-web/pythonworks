def is_anagram(word1,word2):
    is_anagram_word=True
    if len(word1)!=len(word2):
        return False
    
        
    for ch in word1:
         ch_count_in_w1=word1.count(ch)
         ch_count_in_w2=word2.count(ch)
         if ch_count_in_w1!=ch_count_in_w2:
          

            break
    return is_anagram_word
    
print(is_anagram("act","cat"))  
print(is_anagram("silent","listen"))  
