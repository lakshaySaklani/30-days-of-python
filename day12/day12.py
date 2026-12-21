import random

def shuffle_list(lst):
    return random.sample(lst,len(lst))

shuffle_list([i for i in range(10)])

def svn_rdm():
    return random.sample([i for i in range(10)],7)