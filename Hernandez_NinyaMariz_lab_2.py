class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
    
def traverseLinkedList():
        current = head
        while (current):
            print(current.data, end=" -> ")
            current = current.next

node1 = Node('Every Breath You Take by The Police')
head = node1

def insertNodeAtTheBeginning(data):
    global head
    newNode = Node(data)
    
    if(head == None):
        head == newNode
    else:
        newNode.next = head
        head = newNode
    
def insertNodeAtTheEnd(data):
    global head
    newNode = Node(data)
    
    if(head == None):
        head == newNode
    else:
        current = head
        while(current.next != None):
            current = current.next
        current.next = newNode
        
def insertNodeAfterGivenNote(data, node):
    global head
    newNode = Node(data)
    
    if(head == None):
        head = newNode
    else:
        current = head.next
        prev = head
        while(prev.data != node):
            prev = current
            current = current.next
        
        if(current == None):
            print('The note does not exist')
            return
        
    newNode.next = current
    prev.next = newNode
        
node1 = Node('Every Breath You Take by The Police')
head = node1

insertNodeAtTheEnd('Linger by The Cranberries')
insertNodeAtTheEnd('Song about heartbreak and betrayal')
insertNodeAtTheBeginning('I Wanna Be Yours By Arctic Monkeys')
insertNodeAtTheBeginning('Song for deep affection and commitment')
insertNodeAfterGivenNote('Line Without a Hook by Ricky Montgomery','I Wanna Be Yours By Arctic Monkeys' )
insertNodeAfterGivenNote('Song for emotional dependency', 'Line Without a Hook by Ricky Montgomery')

traverseLinkedList()