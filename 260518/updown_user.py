#업앤다운3 (사용자정의함수)에서 Class로 나누기
import random

class UPnDOWN():
        
    # -----------------
    # 저장할 랭킹 리스트
    # -----------------
    
    
    def __init__(self):
        self.ranking = []

    # -----------------
    # 로그인 함수
    # -----------------
    def login(self): #로그인만담당

        아이디 = "ab"
        비밀번호 = "12"

        count = 0

        while count < 3:

            user_id = input("아이디 입력 : ")
            user_pw = input("비밀번호 입력 : ")

            if user_id == 아이디 and user_pw == 비밀번호:
                print("로그인 성공!")
                return True

            else:
                count += 1
                print("로그인 실패!")

        print("3회 실패로 프로그램 종료")
        return False


    # -----------------
    # 게임 함수
    # -----------------
    def game(self): #게임만담당

        target = random.randint(1, 100)
        try_count = 0  #시도횟수

        print("업앤다운 게임 시작!")  # \n 는 줄바꿈  

        while True:

            num = int(input("숫자 입력 : "))
            try_count += 1

            if num < target:
                print("UP!")

            elif num > target:
                print("DOWN!")

            else:
                print("정답!")
                print("시도 횟수 :", try_count)
                break

        # 닉네임 입력
        nickname = input("닉네임 입력 : ")

        # 랭킹 저장
        self.ranking.append([nickname, try_count])  #x[0]은 닉네임, x[1]은 시도횟수

        # 정렬
        self.ranking.sort(key=lambda x: (x[1], x[0]))  #시도횟수먼저비교하고 닉네임비교해라

        # 3등까지만 저장
        if len(self.ranking) > 3:  
            self.ranking.pop()


    # -----------------
    # 랭킹 함수
    # -----------------
    def show_rank(self):

        print("\n=== 랭킹 ===")

        if len(self.ranking) == 0:
            print("등록된 기록이 없음")

        else:
            for i in range(len(self.ranking)):
                print(i + 1, "등")
                print("닉네임 :", self.ranking[i][0])
                print("시도횟수 :", self.ranking[i][1])
                print()


    # -----------------
    # 메뉴 함수
    # -----------------
    def menu(self):

        while True:

            print("\n1. 게임 시작")
            print("2. 랭킹 보기")
            print("3. 게임 종료")

            select = input("번호 입력 : ")

            if select == "1":
                self.game()

            elif select == "2":
                self.show_rank()

            elif select == "3":
                print("게임 종료")
                break

            else:
                print("잘못 입력했습니다.")


# -----------------
# 메인 실행
# -----------------
