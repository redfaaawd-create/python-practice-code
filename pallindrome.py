sentence = input("write here the sentence: ").split()
for i in range(len(sentence)):
    reversesentence = sentence[i][::-1]

    if reversesentence == sentence[i]:
        print(sentence[i])