L = [4, 5, 1, 2, 9, 7, 10, 8]
print ("Original List:", L)

count = 0
for i in L:
    count += i

avg = count / len (L)

print ("Sum =", count)
print ("Average =", avg)

L.sort()

print ("Sorted List:", L)
print ("Minimum value:", L[0])
print ("Maximum value:", L[-1])
