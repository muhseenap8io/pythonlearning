def is_anagram(s, t):
    return sorted(s) == sorted(t)


print(is_anagram("listen", "silent"))  # True
print(is_anagram("hello", "world"))    # False

# Group words that are anagrams of each other.

def group_anagrams(words):
    groups = {}

    for word in words:
        key = ''.join(sorted(word))
        # print(key,sorted(word))

        if key not in groups:
            groups[key] = []

        groups[key].append(word)

    return list(groups.values())


print(group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))

# Find all anagram indices in a string

from collections import Counter

def find_anagrams(s, p):
    result = []
    k = len(p)
    target = Counter(p)

    for i in range(len(s) - k + 1):
        window = s[i:i + k]

        if Counter(window) == target:
            result.append(i)

    return result


print(find_anagrams("cbaebabacd", "abc"))


# Find the anagram pairs in a list
# Input = ["cat", "act", "dog", "god", "tac"]

# Output:
# [("cat", "act"), ("cat", "tac"), ("dog", "god"), ...]

# Check whether two strings are anagrams without sorting
def is_anagram(s, t):
    if len(s) != len(t):
        return False

    freq = {}

    for char in s:
        freq[char] = freq.get(char, 0) + 1

    for char in t:
        if char not in freq:
            return False

        freq[char] -= 1

        if freq[char] < 0:
            return False

    return True


print(is_anagram("listen", "silent"))  # True
print(is_anagram("hello", "world"))    # False


def anagram(words):
    group={}

    for x in words:
        result=''.join(sorted(x))
        if result not in group:
            group[result]=[]
        group[result].append(x) 
    return list(group.values())   

print(anagram(["eat", "tea", "tan", "ate", "nat", "bat"])) 
def group_anagrams(words):
    groups = {}

    for word in words:
        key = ''.join(sorted(word))
        print(key,sorted(word))

        if key not in groups:
            groups[key] = []

        groups[key].append(word)

    return list(groups.values())    

print(group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))   