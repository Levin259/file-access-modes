file1=input("Enter name of 1st file: ")
file2=input("Enter name of 2nd file: ")

f1=open(file1, 'r')
f2=open(file2, 'r')

print('The content of the 1st file before appending is -\n', f1.read())
print('The content of the 2nd file before appending is -\n', f2.read())

f1.close()
f2.close()

f1=open(file1, 'a+')
f2=open(file2, 'r')

f1.write(f2.read())

f1.seek(0)
f2.seek(0)

print('Content of the 1st file after appending is - \n', f1.read())
print('Content of the 2nd file after appending is - \n', f2.read())

f1.close
f2.close
