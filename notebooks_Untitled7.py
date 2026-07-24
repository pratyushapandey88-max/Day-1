import keyword
print(keyword.kwlist)

a=0.1
b=0.2
print(a+b)

import numpy as np
a=np.array([10,20,30,40])
print(a)

import numpy as np
a=np.array([1.2,3.4,0.4])
print(a)

import numpy as np
a=np.array([10,20,30,40])
print(a)

a=np.array([[1,2],[3,4]])

print(a.ndim)

a=np.array([1,2,3])

print(a.ndim)

a = np.array([[[1,2,3],[6,7,9],[2,3,4]]])
print(a.ndim)

a = np.array([[1,2,3],[4,5,6]])

print(a.shape)

a = np.array([[[1,2,3],[6,7,9],[2,3,4]]])
print(a.shape)

a=np.array([1,2,3])

print(a.shape)

a = np.array([[[1,2,3],[6,7,9],[2,3,4]]])
print(a.size)

a = np.array([[1,2,3],[4,5,6]])

print(a.size)

a=np.ones((3,4))

print(a)

a = np.array([[[1,2,3],[6,7,9],[2,3,4]]])
print(a.shape)
print(a.size)
print(a.ndim)
print(a.dtype)

a=np.eye(4)
print(a)

import numpy as np
a=np.ones((3,4))
print(a)

import numpy as np
a=np.zeros((3,4))
print(a)

"""idetity matrix"""

import numpy as np
a=np.eye(4)
print(a)

import numpy as np
a=np.empty((100,100))
print(a)

a=np.arange(10,25,5)
print(a)

a=np.arange(1,100)
print(a)

"""step value"""

a=np.arange(60)
print(a)
b=a.reshape(4,5,3)
print(b)

b=a.reshape(4,5,3)
print(b)

a=np.array([[1,2],[3,4]])
print(a.flatten())

a=np.array([10,20,30,40,])
print(a[0])
print(a[1])
print(a[2])
print(a[3])
print(a[4])

a=np.array([10,20,30,40,50])
print(a[1:4])

a=np.array([10,20,30,40,50])
b=np.array([1,2,3,4,5])
print(a+b)

a=np.array([10,20,30,40,50])
b=np.array([1,2,3,4,5])
print(a/b)

a=np.array([10,20,30,40,50])
b=np.array([1,2,3,4,5])
print(a*b)

a=np.array([10,20,30,40,50])
b=np.array([1,2,3,4,5])
print(a-b)

a=np.array([10,20,30,40,50])
b=np.array([1,2,3,4,5])
print(a**b)

a=np.array([10,20,30,40,50])
b=np.array([1,2,3,4,5])
print(a!=b)

a=np.array([10,20,30,40,50])
b=np.array([1,2,3,4,5])
print(a>b)

import numpy as np
a=np.array

import numpy as np
a=np.zeros((4,4))
print(a)

import numpy as np
a=np.mean((4,5,7))
print(a)

import numpy as np
a=np.median((4,3,6))
print(a)

import numpy as np
a=np.std((4,4,8))
print(a)

a=np.array([10,20,30,40])
a=np.std((4,48))
print(a)



import numpy as np
a=np.array([10,20,30,40])
print(a)

a=np.array([10,20,30,40])
a=np.std((4,48))
print(a)


a=np.array([1,3,5,7,8])
print(np.sqrt(a))

a=np.array([1,3,5,7,8])
print(np.abs(a))

a=np.array([1,3,5,7,8])
print(np.exp(a))

a=np.array([1,3,5,7,8])
print(np.log(a))

a=np.array([1,3,5,7,8])
print(np.sin(a))

a=np.array([1,3,5,7,8])
print(np.cos(a))

a=np.array([1,3,5,7,8])
print(np.tan(a))

 import numpy as np 
a = np.array([1,2,3])
b=a.copy()
b[0]=100
print(a)
print(b)

import numpy as np 
marks=np.array([34,54,65,73,23])
print(marks>80)
print(marks[marks>50])


marks=np.array([34,54,65,73,23])
print("Average:",np.mean(marks))
print("Highest:",np.max(marks))
print("lowest:",np.min(marks))

import pandas as pd 
marks = pd.Series([80,90,75,65])
print(marks) 

fruits = pd.Series(["Apple","Mango","Banana"]) 
print(fruits) 

marks = pd.Series([80,90,75],index=["A","B","C"]) 
print(marks) 
print(marks["C"]) 

import pandas as pd 
student={ "Roll":[101,102,103],
          "Name":["shreyash","rohan","John"], "Marks":[90,95,76] } 
df=pd.DataFrame(student)
print(df) 

employees_data = {
    'Employee ID': [1, 2, 3, 4, 5],
    'Name': ['shreyash', 'mohit', 'baba', 'Marry com', 'David Lee'],
    'Department': ['IT', 'HR', 'Finance', 'Marketing', 'IT'],
    'Salary': [70000, 60000, 85000, 72000, 95000]
}

df_new_employees = pd.DataFrame(employees_data)
display(df_new_employees)


print(df["Name"])

file = open("student.txt", "w")
file.write("This is a test student file.\n")
file.write("Hello, Colab user!\n")
file.close()



file = open("student.txt", "r")
print(file.read())
file.close()

import matplotlib.pyplot as plt

x = [1,7,8,5,4]
y = [34,65,76,0,35]

plt.plot(x,y)

plt.show()

import matplotlib.pyplot as plt

x = [1,2,8,5,4]
y = [1,6,2,0,35]

plt.plot(x,y)

plt.show()




