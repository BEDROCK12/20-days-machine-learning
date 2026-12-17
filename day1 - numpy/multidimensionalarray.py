import numpy as np
array=np.array([[['A','B','C'],['D','E','F'],['G','H','I']],
                [['J','K','L'],['M','N','O'],['P','Q','R']],
                [['S','T','U'],['V','W','X'],['Y','Z',' ']]])
# ndim gives us the dimension of array like here i have entee only one single characte so it will give me zero diimensional array
#0 for a character and 1 for a 1d array and simialy 2d for 2d aray

print(array.ndim)
print(array.shape)
#shape for 2d (rows,colum)
#for 3d (Depth,rows,column)
#for printing particular element of array we have 
# i cna print word usin this 
word = array[2,2,0]+array[0,0,0]+array[2,0,0]+array[0,2,1]
print(word) 