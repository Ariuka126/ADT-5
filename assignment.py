# You can remove 'pass' if you written code in the function
# Each node is a list: [Data, Pointer]. A pointer of -1 means "points to nothing".

# Exercise 1
LinkedList = []
FirstNode = -1
FirstEmpty = 0
# Write code here to fill LinkedList with 6 nodes (see README)
for i in range(6):
    if i < 5:
        LinkedList.append([-1, i + 1])
    else:
        LinkedList.append([-1, -1])

def IsEmpty():
    # Write your code here
    return FirstNode == -1


def IsFull():
    # Write your code here
    return FirstEmpty == -1


# Exercise 2
def Traverse():
    result = []
    CurrentPointer = FirstNode
    while CurrentPointer != -1:
        result.append(LinkedList[CurrentPointer][0])
        CurrentPointer = LinkedList[CurrentPointer][1]
    return result


# Exercise 3
def Search(Data):
    CurrentPointer = FirstNode
    while CurrentPointer != -1:
        if LinkedList[CurrentPointer][0] == Data:
            return CurrentPointer
        CurrentPointer = LinkedList[CurrentPointer][1]
    return -1

def CountNodes():
    count = 0
    CurrentPointer = FirstNode
    while CurrentPointer != -1:
        count = count + 1
        CurrentPointer = LinkedList[CurrentPointer][1]
    return count


# Exercise 4
def InsertFront(Data):
    global FirstNode, FirstEmpty
    if FirstEmpty == -1:
        return False
    NewNode = FirstEmpty
    FirstEmpty = LinkedList[NewNode][1]
    LinkedList[NewNode][0] = Data
    LinkedList[NewNode][1] = FirstNode
    FirstNode = NewNode
    return True


# Exercise 5
def InsertEnd(Data):
    global FirstNode, FirstEmpty
    if FirstEmpty == -1:
        return False
    NewNode = FirstEmpty
    FirstEmpty = LinkedList[NewNode][1]
    LinkedList[NewNode][0] = Data
    LinkedList[NewNode][1] = -1
    if FirstNode == -1:
        FirstNode = NewNode
    else:
        CurrentPointer = FirstNode
        while LinkedList[CurrentPointer][1] != -1:
            CurrentPointer = LinkedList[CurrentPointer][1]
        LinkedList[CurrentPointer][1] = NewNode
    return True

