import numpy as np

# 2-D array
table_data_array = np.array([[10,20,30],
                             [40,50,60],
                             [70,80,90],
                             [100,110,120]])
print(table_data_array)
print(table_data_array[0:2,:])
print(table_data_array[1:3,1:3])
print(table_data_array[:,1])
print(table_data_array[0::2,:])
print(table_data_array[-2:,:])
print(table_data_array[:,0:2])