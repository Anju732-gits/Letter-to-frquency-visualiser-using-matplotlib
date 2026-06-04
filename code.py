import matplotlib.pyplot as plt

name = "Anjali"
freq = {}    #empty dictionary

for letter in name.lower():
    if letter in freq:
        freq[letter] += 1
    else:
        freq[letter] = 1

freq = dict(sorted(freq.items()))    # alphabetical order

plt.bar(freq.keys(), freq.values())
plt.xlabel("Letters")
plt.ylabel("Count")
plt.title("Letter Frequency in Anjali")
plt.show()
