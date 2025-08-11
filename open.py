# used to read and write file 

# with open("comment.txt", "r+")as file:           
#     lines = file.readlines()
#     print(lines)
# with open("javed.txt", "w")as new_file:
#     lines2 = new_file.writelines(lines)
#     print(lines2)    


with open("comment.txt","r+") as file, open("output.txt", "w") as output:
    data = file.read()
    print(data)
    output_result = output.write(data.upper())
    print(output_result)

