


def commofriends():
    group1 = {"Alice", "Bob", "Charlie"}
    group2 = {"Bob", "Diana", "Charlie"}
    group3 = group2.intersection(group1)
    print(group3)

commofriends()


#def stopwords():
    #setofstopword = {"is","a","the","in"}
    #sentence = "Python is a popular language in programming"
   # missing = setofstopword.


def duplicate():
    set1 = {1, 2, 3, 4, 5}
    set2 = {4, 5, 6, 7, 8}
    set3 = set2.intersection(set1)
    print(set3)


duplicate()


def missingelement():
    set1 = {1,2,3,4,5}
    set2 = {4,5,6,7,8}
    set3 = set2.union(set1)
    print(set3)

missingelement()









