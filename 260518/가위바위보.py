import random

# [초기 설정] 로그인 정보와 전적 저장하기
correct_id = "ab"
correct_pw = "12"

total_games = 0
wins = 0
losses = 0

# 1. 로그인 단계 (최대 3번 기회)
login_success = False
fail_count = 0

while fail_count < 3:
    input_id = input("ID를 입력하세요: ")
    input_pw = input("PASSWORD를 입력하세요: ")
    
    if input_id == correct_id and input_pw == correct_pw:
        print("로그인 되었습니다.\n")
        login_success = True
        break  # 로그인 성공하면 반복문 탈출!
    else:
        fail_count += 1
        print(f"아이디 또는 비밀번호가 틀렸습니다. (틀린 횟수: {fail_count}/3)\n")

# 3번 틀려서 로그인에 실패했다면 프로그램 종료
if not login_success:
    print("로그인 3회 실패로 프로그램을 종료합니다.")
    exit()  # 프로그램 강제 종료

# 2. 메인 메뉴 단계 (로그인 성공 시)
while True:
    print("--- 메뉴 ---")
    print("1. 게임 시작")
    print("2. 전적 보기")
    print("3. 게임 종료")
    menu = input("메뉴를 선택하세요: ")
    print()

    if menu == "3":
        print("게임을 종료합니다. 다음에 또 만나요!")
        break
        
    elif menu == "2":
        print("---- 전적 ----")
        print(f"총 게임 수: {total_games}")
        print(f"승리: {wins}")
        print(f"패배: {losses}")
        print("-------------\n")
        
    elif menu == "1":
        # 3. 가위바위보 단계 (공격권 정하기)
        attacker = ""  # 현재 공격자가 누구인지 저장할 변수 ("사용자" 또는 "컴퓨터")
        choices = ["가위", "바위", "보"]
        
        while True:
            user_choice = input("가위/바위/보 중 하나를 입력하세요: ")
            if user_choice not in choices:
                print("잘못 입력하셨습니다. 다시 입력해주세요.")
                continue
                
            computer_choice = random.choice(choices)
            print(f"컴퓨터: {computer_choice}")
            
            if user_choice == computer_choice:
                print("비겼습니다! 다시 가위바위보를 합니다.\n")
                continue  # 비기면 다시 가위바위보 처음으로
                
            # 사용자가 이기는 경우
            elif (user_choice == "가위" and computer_choice == "보") or \
                 (user_choice == "바위" and computer_choice == "가위") or \
                 (user_choice == "보" and computer_choice == "바위"):
                print("사용자가 공격권을 가져갑니다.\n")
                attacker = "사용자"
                break  # 공격권이 정해졌으니 가위바위보 종료
                
            # 컴퓨터가 이기는 경우
            else:
                print("컴퓨터가 공격권을 가져갑니다.\n")
                attacker = "컴퓨터"
                break  # 공격권이 정해졌으니 가위바위보 종료

        # 4. 묵찌빠 단계 (진짜 승부)
        print("[묵찌빠 시작]")
        
        while True:
            print(f"현재 공격자: {attacker}")
            user_choice = input("가위/바위/보 중 하나를 입력하세요: ")
            if user_choice not in choices:
                print("잘못 입력하셨습니다. 다시 입력해주세요.")
                continue
                
            computer_choice = random.choice(choices)
            print(f"컴퓨터: {computer_choice}")
            
            # 둘이 똑같은 것을 냈다면? 현재 공격자가 최종 승리!
            if user_choice == computer_choice:
                print(f"\n{attacker} 승리!")
                
                # 전적 기록하기
                total_games += 1
                if attacker == "사용자":
                    wins += 1
                else:
                    losses += 1
                print()
                break  # 묵찌빠 게임 종료 -> 메인 메뉴로 이동
                
            # 둘이 다른 것을 냈다면? 가위바위보 규칙으로 공격자 바꾸기
            else:
                if (user_choice == "가위" and computer_choice == "보") or \
                   (user_choice == "바위" and computer_choice == "가위") or \
                   (user_choice == "보" and computer_choice == "바위"):
                    attacker = "사용자"
                    print("공격권이 사용자에게 넘어갑니다.\n")
                else:
                    attacker = "컴퓨터"
                    print("공격권이 컴퓨터에게 넘어갑니다.\n")