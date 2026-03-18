import string

def word_frequency(text):
    text = text.translate(str.maketrans('', '', string.punctuation))
    splited_text = text.split()
    output_dict= {}
    for word in splited_text:
        word = word.lower()
        if word not in output_dict:
            output_dict[word] = 1
        else:
            output_dict[word] += 1
    return output_dict

word_dict = word_frequency("Python is an amazing programming language. It is easy to learn, versatile, and widely used in many fields such as web development, data science, and automation. Learning Python can be fun and opens up many opportunities for developers. Python's simplicity and readability make it a great choice for beginners and experts alike.")
sorted_data = dict(sorted(word_dict.items(), key=lambda item: item[1],reverse=True))


for i,(key,value)  in  enumerate(sorted_data.items()):
    if i == 5:
        break
    else:
        print(key)
