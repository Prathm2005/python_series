import os;

directary_path='C:\web development'

content=os.listdir(directary_path)

for item in content:
    print(item)