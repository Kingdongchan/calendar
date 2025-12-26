# 월을 입력할 수 있는 input을 만듬

month_input = input("월을 입력하시오: ")
#31일까지 까지 달
long_month = ["1월" , "3월", "5월", "7월", "8월", "10월", "12월"]

#30일까지 있는 달
short_month = ["4월", "6월", "9월", "11월"]

#2월달
feb_month = "2월"

#31일까지 있는 달을 선택했다면
if month_input in long_month:
    print(f"{month_input}")
    
    for i in long_month:
        for j in range(1,32):
            print(j)

#30일까지 있는 달을 선택했다면
elif month_input in short_month:
    print(f"{short_month}")

    for i in short_month:
        for j in range(1,31):
            print(j)