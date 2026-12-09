class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram_hash = {}

        for i in strs:
            sorted_word = ''.join(sorted(i))

            if sorted_word in anagram_hash:
                anagram_hash[sorted_word].append(i)
            else:
                anagram_hash[sorted_word] = [i]
        return list(anagram_hash.values())
        




        