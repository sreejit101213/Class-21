list1 = ["physics", "chemistry", 1997, 2000]
list2 = [1, 2, 3, 4, 5 ]
list3 = ("a", "b", "c", "d")

my_list = [1, 2, 3]
print (len (my_list))

my_list = [10, 20, "Jessa", 12.50, "Emma"]
print (my_list [1])
print (my_list [4])

my_list = [10, 20, "Jessa", 12.50, "Emma", 25, 50]
print (my_list [2:5])


my_list = [5, 8, "Tom", 7.50, "Emma"]
for item in my_list:
    print (item)

my_list1 = [1, 2, 3]
my_list2 = [4, 5, 6]

my_list3 = my_list1 + my_list2
print (my_list3)

my_list1.extend (my_list2)
print (my_list1)

nestedlist = [2, 4, 6, 8, 10], [1, 3, 5, 7, 9]

print ("Accessing third element of the second list", nestedlist [1] [2])
for i in nestedlist:
    print ("list", i, "elements")
    for j in i:
        print (j)