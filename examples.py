"""Simple examples of Python concepts and idioms.

Run with: python examples.py
"""

import copy
from collections import Counter, defaultdict, namedtuple

# namedtuple: a tuple with named fields (used in sections 3 and 5)
Person = namedtuple("Person", ["name", "age"])


def print_title(text):
    print(f"\n=== {text} ===")


def copies_example():
    print_title("1. Copies")

    a = [1, [2, 3]]

    b = a                  # NOT a copy: b and a are the same object
    c = a.copy()           # shallow copy: new list, but it shares the inner list
    d = copy.deepcopy(a)   # deep copy: everything is independent

    a[0] = 99              # changes the outer level
    a[1].append(4)         # modifies the inner list

    print(b)  # [99, [2, 3, 4]]  -> sees both changes
    print(c)  # [1, [2, 3, 4]]   -> only sees the change in the shared inner list
    print(d)  # [1, [2, 3]]      -> sees neither

    # Classic bug: this repeats the SAME row 3 times
    wrong = [[0] * 3] * 3
    wrong[0][0] = 1
    print(wrong)    # [[1, 0, 0], [1, 0, 0], [1, 0, 0]]  -> every row changed

    # Fix: create a new row on each iteration
    correct = [[0] * 3 for _ in range(3)]
    correct[0][0] = 1
    print(correct)  # [[1, 0, 0], [0, 0, 0], [0, 0, 0]]


def hashables_example():
    print_title("2. Hashables")

    mapping = {(10, 20): "house"}    # OK: a tuple of numbers is hashable
    mapping["list"] = [1, 2, 3]      # OK: VALUES can be of any type
    print(mapping)                   # {(10, 20): 'house', 'list': [1, 2, 3]}

    try:
        mapping[[10, 20]] = "x"      # a list cannot be a key
    except TypeError as error:
        print("List as a key ->", error)

    try:
        {[1, 2]}                     # a list cannot be in a set either
    except TypeError as error:
        print("List in a set ->", error)

    try:
        mapping[(1, [2])] = "x"      # the tuple contains a list: not hashable
    except TypeError as error:
        print("Tuple containing a list ->", error)


def collections_example():
    print_title("3. collections")

    # Counter: counts elements
    counts = Counter("banana")
    print(counts["a"])             # 3
    print(counts.most_common(1))   # [('a', 3)]

    # defaultdict: creates a default value when the key does not exist
    groups = defaultdict(list)
    for word in ["apple", "avocado", "banana"]:
        groups[word[0]].append(word)   # no need to create the list first
    print(dict(groups))            # {'a': ['apple', 'avocado'], 'b': ['banana']}

    # namedtuple: access fields by name or by position
    person = Person("Alice", 30)
    print(person.name, person[1])  # Alice 30


def comprehensions_example():
    print_title("4. Comprehensions and generators")

    nums = [1, 2, 3, 4]

    # Reads as: "x*x, for each x in nums, if x is even"
    print([x * x for x in nums if x % 2 == 0])   # [4, 16]

    pairs = [("a", 1), ("b", 2)]
    print({k: v for k, v in pairs})              # {'a': 1, 'b': 2}

    print({x for x in [1, 1, 2]})                # {1, 2}  -> set without duplicates

    # Without brackets it is a generator: it produces values one at a time,
    # without storing the whole list in memory
    print(sum(x * x for x in nums))              # 30


def iteration_example():
    print_title("5. enumerate, zip, sorted, any/all")

    names = ["Alice", "Bob"]
    ages = [30, 25]

    for i, name in enumerate(names):             # index + value
        print(i, name)                           # 0 Alice / 1 Bob

    for name, age in zip(names, ages):           # iterates over both in parallel
        print(name, age)                         # Alice 30 / Bob 25

    # key sets what to sort by; reverse=True sorts from highest to lowest
    people = [Person("Bob", 25), Person("Alice", 30)]
    sorted_people = sorted(people, key=lambda p: p.age, reverse=True)
    print([p.name for p in sorted_people])       # ['Alice', 'Bob']

    print(any(age > 28 for age in ages))         # True:  at least one matches
    print(all(age > 28 for age in ages))         # False: not all of them match


def unpacking_example():
    print_title("6. Unpacking")

    a, b = 1, 2
    a, b = b, a                    # swaps without a temporary variable
    print(a, b)                    # 2 1

    first, *rest = [10, 20, 30]    # *rest captures the remaining items in a list
    print(first, rest)             # 10 [20, 30]

    base = {"color": "red", "size": "M"}
    extra = {"size": "L"}
    print({**base, **extra})       # {'color': 'red', 'size': 'L'}  -> the last one wins
    print(base | extra)            # same result (Python 3.9+)


def slicing_example():
    print_title("7. Slicing")

    s = "python"                   # s[start:stop:step], stop is not included
    print(s[0:2])                  # py
    print(s[1:-1])                 # ytho    -> without the first and last characters
    print(s[::-1])                 # nohtyp  -> reversed


def fstrings_example():
    print_title("8. f-strings")

    value = 3.14159
    name = "Alice"
    print(f"{value:.2f}")          # 3.14          -> 2 decimal places
    print(f"{name=}")              # name='Alice'  -> name and value, useful for debugging


def truthiness_example():
    print_title("9. Truthiness")

    # All of these values are falsy
    for value in ([], {}, "", 0, None):
        print(repr(value), "->", bool(value))

    items = []
    if not items:                  # better than: if len(items) == 0
        print("There are no items")

    # Careful: 0 is falsy too. If 0 is a valid value, compare against None
    discount = 0
    if discount is not None:       # "if discount:" would skip this block
        print("A discount is defined")


def show_arguments(*args, **kwargs):
    print(args)                    # positional arguments, in a tuple
    print(kwargs)                  # keyword arguments, in a dict


def connect(host, *, timeout=10):
    # Everything after the * must be passed by name
    print(host, timeout)


def arguments_example():
    print_title("10. *args, **kwargs and keyword-only")

    show_arguments(1, 2, color="red")    # (1, 2)  and  {'color': 'red'}
    connect("localhost", timeout=5)      # localhost 5

    try:
        connect("localhost", 5)          # error: timeout must be passed by name
    except TypeError as error:
        print("Without the name ->", error)


# Only runs when this file is executed, not when it is imported
if __name__ == "__main__":
    copies_example()
    hashables_example()
    collections_example()
    comprehensions_example()
    iteration_example()
    unpacking_example()
    slicing_example()
    fstrings_example()
    truthiness_example()
    arguments_example()
