#업앤다운1
import random

# 1부터 100 사이의 랜덤 숫자 생성
target = random.randint(1, 100)

print("=== 업앤다운 게임 ===")
print("1부터 100 사이의 숫자를 맞혀보세요!")

while True:
    # 사용자 입력
    guess = int(input("숫자 입력: "))

    # 정답 비교
    if guess < target:
        print("UP!")
    elif guess > target:
        print("DOWN!")
    else:
        print("정답입니다!")
        break


#업앤다운2
import random

# ------------------------
# 로그인 정보 (계정 1개)
# ------------------------
USER_ID = "ab"
USER_PW = "12"

# 랭킹 저장 리스트
rankings = []


# ------------------------
# 로그인 함수
# ------------------------
def login():
    count = 0

    while count < 3:
        user_id = input("아이디 입력: ")
        user_pw = input("비밀번호 입력: ")

        if user_id == USER_ID and user_pw == USER_PW:
            print("로그인 성공!\n")
            return True
        else:
            count += 1
            print(f"로그인 실패! ({count}/3)\n")

    print("3회 실패로 프로그램 종료")
    return False


# ------------------------
# 업앤다운 게임 함수
# ------------------------
def updown_game():
    target = random.randint(1, 100)
    attempt = 0

    print("\n=== 업앤다운 게임 시작 ===")
    print("1부터 100 사이 숫자를 맞혀보세요!")

    while True:
        guess = int(input("숫자 입력: "))
        attempt += 1

        if guess < target:
            print("UP!")
        elif guess > target:
            print("DOWN!")
        else:
            print(f"정답입니다! 시도 횟수: {attempt}")
            break

    # 닉네임 입력
    nickname = input("닉네임 입력: ")

    # 랭킹 저장
    rankings.append([nickname, attempt])

    # 정렬
    # 1순위: 시도횟수 오름차순
    # 2순위: 닉네임 가나다순
    rankings.sort(key=lambda x: (x[1], x[0])) #sort()는 리스트를 순서대로 정렬하는 함수/ key무엇을기준으로할지
                      #시도횟수먼저비교하고 같으면 닉네임으로 비교해라 
    # 3위까지만 저장
    if len(rankings) > 3:  #len(ranking):랭킹개수
        rankings.pop()  


# ------------------------
# 랭킹 출력 함수
# ------------------------
def show_ranking():
    print("\n=== 랭킹 보기 ===")

    if len(rankings) == 0:
        print("등록된 기록이 없음")
    else:
        for i in range(len(rankings)):
            print(f"{i+1}등 - 닉네임: {rankings[i][0]} / 시도횟수: {rankings[i][1]}")


# ------------------------
# 메인 프로그램
# ------------------------
if login():

    while True:
        print("\n=== 메뉴 ===")
        print("1. 게임 시작")
        print("2. 랭킹 보기")
        print("3. 게임 종료")

        menu = input("메뉴 선택: ")

        if menu == "1":
            updown_game()

        elif menu == "2":
            show_ranking()

        elif menu == "3":
            print("게임 종료")
            break

        else:
            print("잘못된 입력입니다.")





#업앤다운3 (사용자정의함수)
import random


ranking = []

# -----------------
# 로그인 함수
# -----------------
def login(): #로그인만담당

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
def game(): #게임만담당

    target = random.randint(1, 100)
    try_count = 0  #시도횟수

    print("\n업앤다운 게임 시작!")  # \n 는 줄바꿈  
    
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
    ranking.append([nickname, try_count])  #x[0]은 닉네임, x[1]은 시도횟수

    # 정렬
    ranking.sort(key=lambda x: (x[1], x[0]))  #시도횟수먼저비교하고 닉네임비교해라

    # 3등까지만 저장
    if len(ranking) > 3:  
        ranking.pop()


# -----------------
# 랭킹 함수
# -----------------
def show_rank():

    print("\n=== 랭킹 ===")

    if len(ranking) == 0:
        print("등록된 기록이 없음")

    else:
        for i in range(len(ranking)):
            print(i + 1, "등")
            print("닉네임 :", ranking[i][0])
            print("시도횟수 :", ranking[i][1])
            print()


# -----------------
# 메뉴 함수
# -----------------
def menu():

    while True:

        print("\n1. 게임 시작")
        print("2. 랭킹 보기")
        print("3. 게임 종료")

        select = input("번호 입력 : ")

        if select == "1":
            game()

        elif select == "2":
            show_rank()

        elif select == "3":
            print("게임 종료")
            break

        else:
            print("잘못 입력했습니다.")


# -----------------
# 메인 실행
# -----------------
if login():
    menu()



#class
import random

# -----------------------------
# 1. 로그인 관리 클래스
# -----------------------------
class LoginManager:

    def __init__(self):
        self.user_id = "ab"
        self.user_pw = "12"

    def login(self):
        count = 0

        while count < 3:
            user_id = input("아이디 입력 : ")
            user_pw = input("비밀번호 입력 : ")

            if user_id == self.user_id and user_pw == self.user_pw:
                print("로그인 성공!\n")
                return True
            else:
                count += 1
                print(f"로그인 실패! ({count}/3)\n")

        print("3회 실패로 종료")
        return False


# -----------------------------
# 2. 랭킹 관리 클래스
# -----------------------------
class RankingBoard:

    def __init__(self):
        self.rankings = []

    def add_score(self, nickname, try_count):
        self.rankings.append([nickname, try_count])

        # 정렬 (시도횟수 → 닉네임)
        self.rankings.sort(key=lambda x: (x[1], x[0]))

        # TOP 3 유지
        if len(self.rankings) > 3:
            self.rankings.pop()

    def show(self):
        print("\n=== 랭킹 ===")

        if len(self.rankings) == 0:
            print("등록된 기록이 없음")
            return

        for i in range(len(self.rankings)):
            print(f"{i+1}등 - 닉네임: {self.rankings[i][0]} / 시도횟수: {self.rankings[i][1]}")


# -----------------------------
# 3. 업앤다운 게임 클래스
# -----------------------------
class UpDownGame:

    def play(self):

        target = random.randint(1, 100)
        try_count = 0

        print("\n업앤다운 게임 시작!")

        while True:
            num = int(input("숫자 입력 : "))
            try_count += 1

            if num < target:
                print("UP!")
            elif num > target:
                print("DOWN!")
            else:
                print("정답!")
                print("시도 횟수:", try_count)
                break

        nickname = input("닉네임 입력 : ")
        return nickname, try_count


# -----------------------------
# 4. 전체 흐름 관리 클래스
# -----------------------------
class App:

    def __init__(self):
        self.login_manager = LoginManager()
        self.game = UpDownGame()
        self.ranking = RankingBoard()

    def run(self):

        # 로그인
        if not self.login_manager.login():
            return

        # 메뉴
        while True:

            print("\n1. 게임 시작")
            print("2. 랭킹 보기")
            print("3. 종료")

            select = input("선택 : ")

            if select == "1":
                nickname, try_count = self.game.play()
                self.ranking.add_score(nickname, try_count)

            elif select == "2":
                self.ranking.show()

            elif select == "3":
                print("게임 종료")
                break

            else:
                print("잘못된 입력")


# -----------------------------
# 실행
# -----------------------------
app = App()
app.run()