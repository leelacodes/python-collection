def func1():
    list1=[]
    list2=list() # conversion func
    print(list1)
    print("type:", type(list1))

    print(list2)
    print("type:", type(list2))


# func1()



def func2():
    nums=[11,22,33,44,55]
    print(nums)
    print(nums[4])
    print(len(nums))
    nums[2]=45
    print(nums)
    print(nums[0])


# func2()
# func1()

def func3():
    nums = [10,20,30,40,50,60]
    i=0
    while i < len(nums):
        print(nums[i])
        i += 1

    for loop in nums:
        print(loop)      

# func3()        

def func4():
    table=[11,22,33,44,55,66,77]
    # print(table[0])
    # print(table[1])
    # print(table[2])
    # print(table[3])
    # print(table[4])
    # print(table[5])
    # print(table[6])

    # print(table[-1])
    # print(table[-2])
    # print(table[-3])
    # print(table[-4])
    # print(table[-5])
    # print(table[-6])
    # print(table[-7])

    i=-1
    while i >= -len(table):
        print(table[i])
        i -= 1
 
# func4()

def func5():
    nums=[10,20,30,40,50]
    print(nums)
    
    print(len(nums))
    nums.append(60)
    print(nums)
    nums.append(70)
    print(nums)
    nums.append(80,90)
    print(nums)
# func5()

def func6():
    list=[11,22,33,44,55]
    list.append(66)
    print(list)
 
    list.insert(2,77)
    print(list)
    list.insert(0,88)
    print(list)
    list.insert(50,99)
    print(list)
    list.insert(-37,99)
    print(list)
    list.insert(-1,100)
    print(list)
# func6()   


def func7():
    list=[10,20,30,40,50]
    print(list)
    list.pop()
    print(list)
    list.pop()
    print(list)

    list.remove(20)
    print(list)
    list.remove(50)
    print(list)

#func7()

def func8():

    list=[11,22,33,33,44,22,11]
    no = int(input("Enter a number="))
    print(list.count(no))


    print(list)
    

# func8() 


def func9():


    nums=[11,22,33,44,55,66,22,44]
    print("nums=",nums)
    n=22
    nums.remove(n)
    print(nums)

# func9()

def func10():
    list=[11,11,22,33,44,22,44,55]
    print(list)
    n=11
    list.remove(n)
    print(list)

        

# func10()

def func11():
    list=[11,22,11,33,44,11,55,66,22,44]
    # n = int(input("enter a number to delete:"))
    n =11
    cnt = list.count(n)
    print(cnt)
    
    i = 1
    while i <= cnt:
        list.remove(n)
        i += 1
    print(list)    

# func11()

def func12():
    list=[10,20,30,40,50]
    idx = 3
    del list[idx]
    print(list)

# func12()

def func13():
    list=[10,20,30,40]
    list.append([50, 60])
    print(list)

# func13()     

def func14():
    list=[10,20,30,40]
    #  list.extend([50, 60])
    #  print(list)

    # list += [50, 60]
    # print(list)


    list2 = list + [70, 50]
    print(list2)




func14()   






