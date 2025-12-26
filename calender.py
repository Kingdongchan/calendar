# 월을 입력할 수 있는 input을 만듬
calender = []

while True:
    month_input = input("월을 입력하시오: ")

    #종료를 입력한다면 
    if month_input == "종료":
        print("종료합니다.")
        break

    #31일까지 까지 달
    long_month = ["1월" , "3월", "5월", "7월", "8월", "10월", "12월"]

    #30일까지 있는 달
    short_month = ["4월", "6월", "9월", "11월"]

    #2월달
    feb_month = "2월"

    #31일까지 있는 달을 선택했다면
    if month_input in long_month:
        print(f"{month_input}")
        
        for i in range(1,32):
            print(i)
            calender.append(f"{month_input} {i}일")
    #30일까지 있는 달을 선택했다면
    elif month_input in short_month:
        print(f"{short_month}")

        for i in range(1,31):
            print(i)
            calender.append(f"{month_input} {i}일")
    elif month_input in feb_month:
        print(f"{month_input}")
        for i in range(1,29):
            print(i)
            calender.append(f"{month_input} {i}일")
    
    day_input = input("날짜를 입력하시오(숫자만): ")

    if day_input == "종료":
        print("종료합니다.")
        break

    calender_target = f"{month_input} {day_input}일"

    if calender_target in calender:
        memo = input("메모: ")
        for i in range(len(calender)):
            if calender[i] == calender_target:
                calender[i] = f"{calender_target} - 메모: {memo}"
                print("저장되었습니다.")
                break