
"""
문제 2) 위 data.txt 파일에 “11번째 줄입니다.” 를 a 모드로 추가하고 출력하는 프로그램을 작성하시오.
"""

# region 
# with open("data.txt", "w", encoding="utf-8") as file:
#     for lineIndx in range(1, 11):
#         file.write(f"{lineIndx} 번째 줄입니다.\n")

# with open("data.txt", "a", encoding="utf-8") as fAppender:
#     cntTotalLines = 11
#     fAppender.write(f"{cntTotalLines} 번째 줄입니다.")

# with open("data.txt", "r", encoding="utf-8") as fReader:
#     print(fReader.read())
# endregion


"""
문제 1) 예외처리를 이용해 다음 조건을 만족하는 프로그램을 작성하시오.
	1. 사용자로부터 숫자를 입력받아 제곱값을 출력
	2. 숫자가 아닌 값을 입력하면 “올바른 숫자를 입력하세요!”라는 메시지를 출력하고,
	   올바른 숫자가 입력될 때 까지 반복
"""

# region 
# while True:
#     try:
#         inputNum = int(input("숫자를 입력하세요 : "))
#         print(f"입력숫자 : {inputNum} 의 제곱은 {inputNum ** 2}")
#         break;
#     except Exception as e:
#         print("올바른 숫자를 입력하세요!")

# print("프로그램 정상 종료")
# endregion


"""
문제 2) map() 함수와 람다 함수를 사용해 리스트 [10, 20, 30, 40, 50]의 각 요소를 제곱한 결과를 출력하는 프로그램을 작성하시오.
"""
# region 
# inputList = [10, 20, 30, 40, 50]

# for val in list(map(lambda num: num ** 2, inputList)):
#     print(val)
# endregion

"""
문제 1) 주어진 문자열에서 python으로 시작하는 모든 문장을 찾아 출력하는 프로그램을 작성하시오.
"""
# region 
# data = """python one
# life is too short
# python two
# you need python
# python three"""

# import re

# for dstr in re.findall(r"^python.*", data, re.MULTILINE):
#     print(dstr)
# endregion


"""
문제 2) 사용자로부터 이메일 주소를 입력받고, 올바른 이메일 형식인지 검증하는 프로그램을 작성하시오.
	이메일 형식: user@example.com

"""
# region 
# mailex = "user@example.com"

# import re
	

# pObj = re.compile(r"[a-z0-9]+[.]?[a-z0-9]+[@][a-z]{2,}[.][a-z]{2,}")

# while True:
#     mail = input("메일 주소를 입력하세요 : ")
#     mResult = pObj.search(mail)

#     if mResult is not None:
#         print(f"{mail} 로 메일을 생성하였습니다.")
#         break;
    
#     print("잘못된 메일 형식입니다")

# endregion

"""
문제 2) 제너레이터 함수를 만들어 1부터 n까지 숫자의 제곱을 생성하는 프로그램을 작성하시오.
"""
def squaresTo(maxNum):
    for num in range(1, maxNum + 1):
        yield num**2

n = 10
genIterSquare = squaresTo(n)

for sqNum in genIterSquare:
    print(sqNum)
