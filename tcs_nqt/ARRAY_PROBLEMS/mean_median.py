def meanandmedian(arr):

    def mean():
        return sum(arr)//len(arr)
    def median():
        arr.sort()
        if len(arr)%2==0:
            return arr[len(arr)//2]+arr[(len(arr)//2)-1]
        else:
            return arr[len(arr)//2]
    mea,med=mean(),median()
    return mea,med
print(meanandmedian([2,4,5,6,6,]))

        