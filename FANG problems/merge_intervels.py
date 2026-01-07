#merge intervels
#sample input2
#intervels=[[1,4],[4,8],[10,12]]
#o/p=[1,8],[10,12]

class MergeIntervels:
    def solution(self,intervels):
        merged=[]
        merged.append(intervels[0])
        for lst in intervels:
            if merged [-1][1]>=lst[0]:
                merged [-1][1]=lst[1]
            else:
                merged.append(lst)

        return merged    
merge_instance=MergeIntervels()
print(merge_instance.solution([[1,4],[4,8],[10,12]]))   


