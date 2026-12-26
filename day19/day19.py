import re

stop_words = ['i', 'me', 'my', 'myself', 'we', 'our', 'ours', 'ourselves', 'you', "you're", "you've", "you'll", "you'd", 'your', 'yours', 'yourself', 'yourselves', 'he', 'him', 'his', 'himself', 'she', "she's", 'her', 'hers', 'herself', 'it', "it's", 'its', 'itself', 'they', 'them', 'their', 'theirs', 'themselves', 'what', 'which', 'who', 'whom', 'this', 'that', "that'll", 'these', 'those', 'am', 'is', 'are', 'was', 'were', 'be', 'been', 'being', 'have', 'has', 'had', 'having', 'do', 'does', 'did', 'doing', 'a', 'an', 'the', 'and', 'but', 'if', 'or', 'because', 'as', 'until', 'while', 'of', 'at', 'by', 'for', 'with', 'about', 'against', 'between', 'into', 'through', 'during', 'before', 'after', 'above', 'below', 'to', 'from', 'up',
              'down', 'in', 'out', 'on', 'off', 'over', 'under', 'again', 'further', 'then', 'once', 'here', 'there', 'when', 'where', 'why', 'how', 'all', 'any', 'both', 'each', 'few', 'more', 'most', 'other', 'some', 'such', 'no', 'nor', 'not', 'only', 'own', 'same', 'so', 'than', 'too', 'very', 's', 't', 'can', 'will', 'just', 'don', "don't", 'should', "should've", 'now', 'd', 'll', 'm', 'o', 're', 've', 'y', 'ain', 'aren', "aren't", 'couldn', "couldn't", 'didn', "didn't", 'doesn', "doesn't", 'hadn', "hadn't", 'hasn', "hasn't", 'haven', "haven't", 'isn', "isn't", 'ma', 'mightn', "mightn't", 'mustn', "mustn't", 'needn', "needn't", 'shan', "shan't", 'shouldn', "shouldn't", 'wasn', "wasn't", 'weren', "weren't", 'won', "won't", 'wouldn', "wouldn't"]

# Extract all incoming email addresses as a list from the email_exchange_big.txt file.
pattern = re.compile('[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}')
with open('email_exchanges_big.txt') as file:
    emails = []
    for line in file:
        if line.startswith('From'):
            if match := re.search(pattern, line):
                emails.append(match.group(0))

# Find the most common words in the English language. Call the name of your function find_most_common_words, it will take two parameters - a string or a file and a positive integer, indicating the number of words. Your function will return an array of tuples in descending order. Check the output
def find_most_common_words(input, number):
    words = {}
    word_re = re.compile(r'\b[a-zA-Z]+\b')
    with open(input,encoding='utf-8') as file:
        for line in file:
            for word in word_re.findall(line.lower()):
                words[word] = words.get(word, 0) + 1
    most_common_words = sorted(words.items(),key=lambda item: item[1],reverse=True)[:int(number)]
    return [(frequency, text) for text, frequency in most_common_words]

find_most_common_words('melina.txt',10)
find_most_common_words('trump.txt',10)
find_most_common_words('obama.txt',10)
find_most_common_words('michelle.txt',10)

# Write a python application that checks similarity between two texts. It takes a file or a string as a parameter and it will evaluate the similarity of the two texts. For instance check the similarity between the transcripts of Michelle's and Melina's speech. You may need a couple of functions, function to clean the text(clean_text), function to remove support words(remove_support_words) and finally to check the similarity(check_text_similarity). List of stop words are in the data directory
word_re = re.compile(r"[a-zA-Z]+")

def clean_text(text, stop_words):
    words = word_re.findall(text.lower())
    return {word for word in words if word not in stop_words}

def check_text_similarity(file1, file2, stop_words):
    stop_set = {w.lower() for w in stop_words}
    with open(file1,encoding='utf-8') as f1:
        words1 = clean_text(f1.read(),stop_set)
    with open(file2,encoding='utf-8') as f2:
        words2 = clean_text(f2.read(),stop_set)
    union = words1 | words2
    return len(words1 & words2) / len(union) if union else 0

# Find the 10 most repeated words in the romeo_and_juliet.txt
with open('romeo_and_juliet.txt',encoding='utf-8') as ro:
    ro_words = re.findall(r'\b[a-zA-Z]+\b',ro.read(),re.I)
    word_frequency = {}
    for word in ro_words:
        word_frequency[word] = word_frequency.get(word, 0) + 1
    ro_most_repeated = [word for (word, weight) in sorted(word_frequency.items(),key=lambda item: item[1],reverse=True)][:10]
print(ro_most_repeated)

# Read the hacker news csv file and find out:
    # Count the number of lines containing python or Python
with open('hacker_news.csv',encoding='utf-8') as hn:
    python_count = sum(1 for line in hn if re.search(r'\bpython\b', line, re.I))
    # Count the number lines containing JavaScript, javascript or Javascript
    javascript_count = sum(1 for line in hn if re.search(r'\bjavascript\b', line, re.I))
    # Count the number lines containing Java and not JavaScript
    java_count = sum(1 for line in hn if re.search(r'\bjava\b', line, re.I) and not re.search(r'\bjavascript\b', line, re.I))