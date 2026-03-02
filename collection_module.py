#collections module is a built-in module
from collections import Counter

numbers = [1,2,3,4,4,4,5,5,6]
count = Counter(numbers)
print(count)

from collections import defaultdict  #dictionary with default value
dd = defaultdict(int) # Default value is 0
print(dd['missing'])

from collections import deque
#A double-ended queue, optimized for fast append/pop from both ends.
dq = deque([10,20,30])
dq.appendleft(5)
dq.append(40)
dq.pop()
print(dq)

from collections import namedtuple
# Create a named tuple class
Point = namedtuple('Point', ['x', 'y'])
p1 = Point(10, 20)
p2 = Point(x=5, y=15)
print(p1.x, p1.y) 
print(p1[0], p1[1]) 
print(p2.x, p2.y)
# Named tuples are immutable
# p1.x = 30 # Error!

Person = namedtuple('Person', ['name', 'age', 'city'])
person = Person('Alice', 25, 'New York')
print(person.name) 
print(person._asdict()) #converts a namedtuple into an OrderedDict

from collections import OrderedDict
#Dictionary that remembers insertion order
d = OrderedDict()
d['a'] = 1
d['b'] = 2
print(d)

regular = {'banana': 3, 'apple': 5, 'cherry': 1}
ordered = OrderedDict()
ordered['banana'] = 3
ordered['apple'] = 5
ordered['cherry'] = 1
# Move to end
ordered.move_to_end('banana')
print(ordered) 
ordered.popitem(last=False) # Pop from beginning
print(ordered) 