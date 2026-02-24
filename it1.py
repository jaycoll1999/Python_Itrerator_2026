# iterator : When we want fectgh single element in the particluar list,tuple,set or dict tahat time we used 
# iterator.
# print(name.__next__())
# print(next(name))

name=["Suresh","Ramesh","Dhiresh","Jignesh","Bhavesh"] #Creating list here
name=iter(name) #creating the iterator object for list

# using next()to print sinlge element from the list using next value
print(name.__next__())
print(name.__next__())
print(name.__next__())
print(name.__next__())

print(next(name))