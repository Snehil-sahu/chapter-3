# to read a file we use the read() function. It reads the entire file and returns it as a string. The syntax is:
f = open("file.txt",)
data = f.read()
print(data)
f.close()

# To write a file we use the write() function. It writes a string to the file. The syntax is:
st =" hey snehil this is a test file"
f = open("myfile.txt", "w")
f.write(st)
f.close()
