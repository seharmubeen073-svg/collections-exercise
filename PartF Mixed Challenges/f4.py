#task4


name = "abdullah"

vowels = set(name) & set("aeiou")
vowel_list = list(vowels)
vowel_list.sort()
print(vowel_list, len(vowel_list))