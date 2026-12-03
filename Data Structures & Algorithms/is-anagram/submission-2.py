class Solution:

    def char_counter(self, character):
        data = {}
        for i in range(len(character)):
            if character[i] not in data.keys():
                data[character[i]] = 1
            else: data[character[i]] += 1
        return data


    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): return False

        dummy_s = self.char_counter(s)
        dummy_t = self.char_counter(t)

        checker = True
        for key, val in dummy_s.items():
            if key not in dummy_t or val != dummy_t[key]:
                return False
        return True