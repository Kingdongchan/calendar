# 월을 입력할 수 있는 input을 만듬
calender = []

while True:
    month_input = input("월을 입력하시오: ")

    #종료를 입력한다면 
    if month_input == "종료":
        print("종료합니다.")
        break
    
    if month_input == "확인":
        print(calender)
        continue

    #31일까지 까지 달
    long_month = ["1월" , "3월", "5월", "7월", "8월", "10월", "12월"]

    #30일까지 있는 달
    short_month = ["4월", "6월", "9월", "11월"]

    #2월달
    feb_month = "2월"

    if month_input in long_month:
        day_end = 31
    elif month_input in short_month:
        day_end = 30
    elif month_input in feb_month:
        day_end = 28

    for i in range(1,day_end+1):
        print(f"{month_input} {i}일")
        add_month = f"{month_input}월 {i}일"
        calender.append(add_month)

    day_input = input("날짜를 선택하세요: ")

    for j in range(len(calender)):
        calender_inside = calender[j]

        if day_input in calender_inside and month_input in calender_inside:

            memo = input("메모: ")

            calender[j] = f"{calender_inside} 메모 - {memo}"
            break
        elif day_input == "종료":
            
            break
