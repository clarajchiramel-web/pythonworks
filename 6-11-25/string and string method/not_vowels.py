def consonant_count(word):
      
  VOWELS="aeiou"
  v_count=0

  for ch in word.casefold():
    if ch not in VOWELS and ch.isalpha():
      v_count+=1
  return v_count



print(consonant_count("hello"))
print(consonant_count("hello123"))
      