class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        # given an array with wordfs, i want to return a new array where all the strs which are anagrams are grouped in sublists. 

        # ['banano', 'apple', 'banano'] => [['banano', 'banano'], ['apple']]

        # traverse the array and add the anagram as key and set the values as a list. Each time we find a str, we create a new key. if we have any subsequent word which is an anagram, we simply append it to the list {'act' : ['act', ], 'opst': [potds]}
        #return [sorted_hash.values]


        sorted_hash = {}

        for word in strs:
            sorted_word = ''.join(sorted(word))
            if sorted_word in sorted_hash:
                sorted_hash[sorted_word].append(word)
            else:
                sorted_hash[sorted_word] = [word]
        return list(sorted_hash.values())

