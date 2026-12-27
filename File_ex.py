#Assign file
file_name = open(r"C:\Users\320203520\OneDrive - Philips\Philips Data\GitHub Projects\Film Names.txt","r")
#Trim the file contents for reading
line_list = file_name.readlines()
for line in line_list:
    bits = line.split("\t")
    #print(bits)
    film_name,film_num = bits
    print(film_name + "------" + film_num.strip())
file_name.close()