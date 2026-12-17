import numpy as np
array=np.array([[1,2,3,4],[5,6,7,8,],[9,10,11,12,],[13,14,15,16]])
array1=np.array([[['A','B','C'],['D','E','F'],['G','H','I']],
                [['J','K','L'],['M','N','O'],['P','Q','R']],
                [['S','T','U'],['V','W','X'],['Y','Z',' ']]])
print("_____ROW SELECTION____ \n")
# for slicing first method is 
#array[start:end:steps]
# if i only put one int like array[2] then it will prinnt that only the recent layer like in 2d it will print only row and in 3d the whole square
print(array1[1] )## prints only that layer print(array1[1:]) prints everythin from that 
# step prints int steps 
print(array[::2]) # same rule goes for start  step = -1 will return all elemnents reversed
print("reversed")
print(array1[::-1])
print("_____COLUM SELECTION____ \n")
print(array[:,1])# gives 2nd element of colum from every row
print(array1[:,1:4])#gives every element in 2 to 4 of all rows and add one more and it willl give steps
#print(array[:,::2]) starin from zeroo skipping from 2 steps
print("Both selection and one place")
print(array[2:,:2])
