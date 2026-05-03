"""
2. 다음 코드의 실행 결과는 무엇인가요?
"""

# region 
# nums = [1, 2, 3]
# it = iter(nums)
# print(next(it))
# print(next(it))
# endregion



"""
3. 다음 코드의 출력 결과는 무엇인가요?
"""

# region 3번 문제 

# def my_gen():
#     yield 1
#     yield 2
#     yield 3
# gen = my_gen()
# print(next(gen))
# print(next(gen))

# endregion

"""
4. 다음 중 제너레이터 표현식의 올바른 예는 무엇인가요?
"""


# genCompre = (x * 2 for x in range(5))
# print(type(genCompre))                  # <class 'generator'>


"""
5. 다음 코드의 실행 결과는 무엇인가요?
"""


"""
6. 주어진 리스트를 이터레이터로 변환하고, 각 요소를 하나씩 출력하는 프로그램을 작성하세요.
numbers = [1, 2, 3, 4, 5]

"""

# region 
# numbers = [1, 2, 3, 4, 5]

# for num in iter(numbers):
#     print(num)
# endregion


"""
7. 주어진 리스트에서 next() 함수를 사용하여 각 요소를 하나씩 출력하세요. StopIteration 예외를 처리하여 출력이 끝날 때까지 반복되도록 하세요.
fruits = ["apple", "banana", "cherry"]
"""

# region 
# fruits = ["apple", "banana", "cherry"]

# iterFruits = iter(fruits)


# try:
#     print(next(iterFruits))
#     print(next(iterFruits))
#     print(next(iterFruits))
    
#     print(next(iterFruits))

# except Exception as e:
#     print(e)
# endregion


"""
8. 0부터 9까지의 숫자를 이터레이터로 순회하며, 각 숫자의 제곱을 출력하는 프로그램을 작성하세요.
"""
# region 
# class IterSqare:
#     def __init__(self, data):
#         self.data = data
#         self.pos = 0

#     def __iter__(self):
#         return self

#     def __next__(self):
#         if self.pos >= len(self.data):
#             raise StopIteration("더 이상 데이터 없음")
        
#         value = self.data[self.pos] ** 2
#         self.pos += 1

#         return value

# iterNums = IterSqare(range(10))

# try:
#     for sqNum in iterNums:
#         print(sqNum)
# except:
#     pass

# endregion



"""
9. 0부터 10까지의 숫자 중 짝수만 출력하는 프로그램을 작성하세요. 이때, 이터레이터를 사용해야 합니다.
"""
# class EvenNums:
#     def __init__(self, maxNum):
#         self.data = range(maxNum + 1)
#         self.pos = 0
#     def __iter__(self):
#         return self
        
#     def __next__(self):
#         for num in self.data:
#             if self.pos >= len(self.data):
#                 raise StopIteration("끝!!!")

#             value = self.data[self.pos]
#             self.pos += 1
#             if value % 2 == 0:
#                 return value 

# iterEvens = EvenNums(10)
# for num in iterEvens:
#     print(num)


# comprehension을 쓰면
# genIter = (num for num in range(11) if num % 2 == 0)

# for num in genIter:
#     print(num)


"""
10. MyRange라는 이름의 클래스를 만들어, range()와 같은 기능을 하는 이터레이터를 작성하세요. start, stop, step을 인자로 받아서 동작해야 하며, __iter__()와 __next__() 메서드를 구현해야 합니다.
"""

# region 
# class MyRange:
#     def __init__(self, start, stop, step):
#         self.start = start
#         self.stop = stop
#         self.step = step
        
#     def __iter__(self):
#         return self

#     def __next__(self):
#         if self.step > 0 and self.start >= self.stop:
#             raise StopIteration

#         if self.step < 0 and self.start <= self.stop:
#             raise StopIteration

#         value = self.start
#         self.start += self.step
#         return value

# my_range = MyRange(0, 10, 2)
# for i in my_range:
#     print(i, end="/")
# endregion