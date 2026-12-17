import numpy as np
array=np.array([1.01,2.5,3.99])
print(np.sqrt(array))
print(np.round(array))
print(np.floor(array))
print(np.ceil(array))
# it asla have some constant 
print(np.pi)
radii = np.array([1,2,3])
# Printing area of a circle
print(np.pi*radii**2)
## ELEMENT WISE OPERATION 
array1=np.array([1,2,3,4])
array2=np.array([5,6,7,8])
print(array1+array2) # same for all other arithmetic functions
## COMPARISION OPERATORS
score=np.array([30,45,60,78,100])
print(score==100)
print(score >= 60)
score[score<60]=0
print(score)