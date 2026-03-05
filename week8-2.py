#24331A05E2
#to take the list of tuples and sorts the list of tuples in increasing order by the last element in each tuple.
lst=[(1,2),(3,1),(5,4),(6,3)]
lst2=sorted(lst,key= lambda x: x[-1])
print(lst2)