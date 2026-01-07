# create function display_vowel_and_cosonant_count with parameter word
# print count of consonants and vowels


def display_vowel_and_consonant_count(word):
    v_count=0
    c_count=0
    VOWELS="aeiou"
    for ch in word.casefold():
        if ch.isalpha():
            if ch in VOWELS: 
              v_count+=1
          
 
            else:
                c_count+=1  
               
            
    print("vowel_count:",v_count)
    print("consonant_count:",c_count)  
            
display_vowel_and_consonant_count("hello")      


    
 