word="learningpythonisfun"
vowels="aeiou"
count=0
for i in range(0,len(word)):
    if word[i] in vowels:
        count=count+1
print("number of vowels",count)