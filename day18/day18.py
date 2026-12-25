import re

sentence = '''%I $am@% a %tea@cher%, &and& I lo%#ve %tea@ching%;. There $is nothing; &as& mo@re rewarding as educa@ting &and& @emp%o@wering peo@ple. ;I found tea@ching m%o@re interesting tha@n any other %jo@bs. %Do@es thi%s mo@tivate yo@u to be a tea@cher!?'''

def clean_text(sentence):
    return re.sub('[!@#$%&*.,;?]','',sentence)
cleaned_text = clean_text(sentence)

def most_frequent_words(sentence):
    frequency = {}
    for word in sentence.split():
        if word not in frequency:
            frequency[word] = 1
        else:
            frequency[word] += 1
    sorted_frequency = sorted(frequency.items(),key=lambda item: item[1],reverse=True)[:3]
    swapped = [(count, word) for word, count in sorted_frequency]
    return swapped