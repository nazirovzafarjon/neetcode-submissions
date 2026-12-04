class Solution:
    # def char_counter(self, character):
    #     data = {}
    #     for i in range(len(character)):
    #         if character[i] not in data.keys():
    #             data[character[i]]= 1
    #         else:
    #             data[character[i]] += 1
    #     return data


    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        datas = {

        }
        for i in range(len(strs)):
            if tuple(sorted(strs[i])) not in datas.keys():
                datas[tuple(sorted(strs[i]))] = [strs[i]]
            else:
                datas[tuple(sorted(strs[i]))].append(strs[i])
        
        return list(datas.values())