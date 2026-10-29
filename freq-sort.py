def frequencySort( s):
        freq = {}

        for char in s:
            freq[char] = freq.get(char, 0) + 1

        result = sorted(freq.keys(), key=lambda char: (-freq[char], char))

        return result

print(frequencySort('tree'))


# sorted(freq.keys(), key=lambda x: (-freq[x], x))
# 't'

# freq['t'] = 1
# Lambda returns (-1, 't')



# 'r'

# freq['r'] = 1
# Lambda returns (-1, 'r')



# 'e'

# freq['e'] = 2
# Lambda returns (-2, 'e')
