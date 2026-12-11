# def say_hello():
#     print("Hello world")

# say_hello()

# def say_hello(name, surname):
#     print(f"Hello {name} {surname}")

# say_hello("YODA", "Yoda")


# def sqrt(number):
#     return number ** 0.5

# x = sqrt(144)
# print(x)


# def check_even(number):
#     return number % 2 == 0

# print(check_even(100))
# print(check_even(99))


# def sample(a, b, c):
#     print(a)
#     print(b)
#     print(c)

# sample(1, 2 , 3)

# def sum_all_numbers(a, b, c = 0):
#     print(a + b + c)


# sum_all_numbers(10, 20, 30)


# def many_values(a, b = 0, *args):
#     print("A", a)
#     print("B", b)
#     print(args)

# many_values(10, "hello", 10, 20, 30, 40, 50)


# def many_kw_values(**kwargs):
#     print(kwargs)

# many_kw_values(name="Jack", surname="Smith")

# from typing import Any,Optional

# def say_hello(name: str, number: int | float, gifts: list[str], person_dict: dict[str, Any], age: Optional[int] = 0) -> None:
#     print("hello", name)
#     print(number ** 2)
#     print(person_dict)
#     print(age)
#     for gift in gifts:
#         print(gift)
# say_hello("Nazar", 100, ["1", "2"])



# def say_hello(name: str) -> None:
#     if name:
#         print("hello", name)
#     return

# print(say_hello(""))


# a, b, c = 10, 20, 30

# def sample():
#     a, b, c = 1,2,3
#     print("local", a,b,c)a, b, c = 10, 20, 30

# def sample():
#     a, b, c = 1,2,3
#     print("local", a,b,c)

# sample()
# print("global", a,b,c)

# sample()
# print("global", a,b,c)





# import time

# def wraper(fn):
#     print("starting...")
#     time.sleep(1)
#     fn()
#     time.sleep(1)
#     print("Stopping...")
#     time.sleep(1)


# def some_process():
#     print("processing")

# wraper(some_process)





# import helpers

# print(helpers.double(100))
# print(helpers.PI)

# from helpers import PI, double

# print(PI)
# print(double(100))

x = [(4,5), (9,0), (8,3), (4,8), (9,3)]

courses = ["Math", "Physics", "geo", "art"]

# def sorter(val):
#     return val[-1]
# x.sort(key=sorter)
# print(x)

def sorter (courses):
    return courses.lower()

courses.sort(key=sorter)
print(courses)

courses.sort(key=lambda courses: courses.lower)
print(courses)