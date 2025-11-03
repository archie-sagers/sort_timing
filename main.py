import numpy as np
import random
import time
import matplotlib.pyplot as plt

# Worst Case Scenario

def timeit(somefunc,alist,repeats=1,**kwargs):
    """Times how long a given function takes"""
    times=[]
    for i in range(repeats):
        starttime=time.time()
        ans=somefunc(alist,**kwargs)
        endtime=time.time()
        timetaken=endtime-starttime
        times.append(timetaken)
    
    mean=np.mean(times) # compute the mean time taken
    stdev=np.std(times) # compute the standard deviation of times taken (how variable is the time taken)
 
    return (mean, stdev)   #The first output will be the mean time taken and 
                          #the second output will be the standard deviation of times taken

def create_random_list(n,startno=1,endno=1000000):
    """Creates a random list"""
    result=[]
    while n >0:
        result.append(random.randint(startno,endno))
        n-=1
    return result

def insertion_sort(alist):
    """Uses the insertion sort method to return a sorted list"""
    for index in range(1,len(alist)):
        item = alist[index]
        sofar = index - 1
        while sofar>-1 and alist[sofar]>item:
            alist[sofar+1]=alist[sofar]
            sofar = sofar - 1
        alist[sofar+1] = item
    return alist

def merge_sort(argument):
    """Uses merge sort on a list and then recursively sends its output to merge"""
    if len(argument) <=1:
        return argument

    mid = len(argument) // 2
    left_half = merge_sort(argument[:mid])
    right_half = merge_sort(argument[mid:])

    return merge(left_half, right_half)

def merge(left, right):
    """Returns a sorted list using merge sort"""
    sorted_list = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            sorted_list.append(left[i])
            i += 1

        else:
            sorted_list.append(right[j])
            j += 1

    sorted_list.extend(left[i:])
    sorted_list.extend(right[j:])
    return sorted_list

# Variables

xs = []
random_list = []
random_list2 = []
ys = []
unsorted = []
stdev_times = []
ys_merge = []
stdev_times_merge = []

for n in range(10, 50000, 100):
    """Creates random lists and sorts them with insertion and merge"""
    xs.append(n)
    random_list.append(create_random_list(n))
    mean, stdev = timeit(insertion_sort, random_list)  # unpack tuple
    random_list2.append(create_random_list(n))
    mean2, stdev = timeit(merge_sort, random_list)  # unpack tuple
    ys_merge.append(mean2)
    stdev_times_merge.append(stdev)
    ys.append(mean)
    stdev_times.append(stdev)
    

# Results plotted on graph
plt.scatter(xs,ys_merge,label='Merge Sort') 
plt.scatter(xs,ys,label='Insertion Sort') 
plt.legend(loc='upper left')
plt.xlabel('Length of list')
plt.ylabel('Time (s)')
plt.title('Time to Sort a Random List')