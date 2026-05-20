import numpy as np
arr1=np.array([1,2,3])
arr2=np.array([[1,2,3,4],[5,6,7,8],[2,4,5,6]],dtype=float)
print(arr1.ndim)
print(arr1.shape)
print(arr2.shape)
print(arr2.size)
print(arr2.dtype)
print(arr2.itemsize)
b=np.arange(50,100)
print(b[2])
print(b)
###arithematic operation on the ndarray
c=b*20
print(c)
##### matrix operations
d=c+b
print(d)
e=c*b
print(e)

