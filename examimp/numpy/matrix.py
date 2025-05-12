from numpy import array
import numpy as np
from numpy.linalg import inv
from numpy import trace
a=array([[2,3,4],[9,8,7]])
b=array([[2,3,4],[9,8,7]])
# b=inv(a)
# print(b)
b=trace(a)
print(b)
c=a.dot(b)
print(c)
print(np.random.randint(9))
v=np.random.randint(1,8,size=(3,4))
print(v)
j=np.random.choice([2,35,6,7],size=(9,2))
print(j)
i=np.random.shuffle(c)
print(i)