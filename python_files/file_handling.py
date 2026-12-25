f =open("/Users/shreyaskumbhar2006/Desktop/Python_files/python_files/intro.txt", "w")

data =f.read()

print(data)


data2 =f.write("Python uses clean indentation instead of complex brackets or semicolons, making it closely resemble everyday English and ideal for beginners.")

print(data2)


f.close()