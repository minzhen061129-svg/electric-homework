import joblib

model = joblib.load("model.joblib")

def main():
    print("===== 가정 전기요금 예측 프로그램 =====")
    while True:
        print("\n==== 메뉴 ====")
        print("1. 기능1 : 월 전기요금 예측")
        print("2. 기능2 : 목표요금 기준 허용 전력량 추정")
        print("3. 기능3 : 가정 전력 사용 효율 평가")
        print("0. 프로그램 종료")
        select = input("원하는 기능 번호 입력 : ")

        if select == "1":
            print("\n---기능1: 월 전기요금 예측---")
            avg_temp = float(input("월 평균 실내온도 입력: "))
            family = int(input("가구 구성원 수 입력: "))
            kwh = float(input("월 예상 전력사용량(kWh): "))
            input_data = [[avg_temp, family, kwh]]
            pred_bill = model.predict(input_data)[0]
            print(f"✅ 예측 월 전기요금 : {pred_bill:.0f} 원")

        elif select == "2":
            print("\n---기능2: 목표요금 기준 허용 전력량 추정---")
            avg_temp = float(input("월 평균 실내온도 입력: "))
            family = int(input("가구 구성원 수 입력: "))
            target_bill = float(input("목표 전기요금 입력(원): "))

            low, high = 0.0, 1000.0
            for _ in range(100):
                mid = (low + high) / 2
                pred = model.predict([[avg_temp, family, mid]])[0]
                if pred < target_bill:
                    low = mid
                else:
                    high = mid
            print(f"✅ 목표요금 이하로 사용 가능한 최대 전력량: {low:.1f} kWh")

        elif select == "3":
            print("\n---기능3: 가정 전력 사용 효율 평가---")
            avg_temp = float(input("월 평균 실내온도 입력: "))
            family = int(input("가구 구성원 수 입력: "))
            real_kwh = float(input("실제 전력 사용량(kWh): "))
            real_bill = float(input("실제 전기요금(원): "))

            pred_data = [[avg_temp, family, real_kwh]]
            pred_bill = model.predict(pred_data)[0]

            if real_bill <= pred_bill:
                grade = "효율 좋음"
            else:
                grade = "효율 나쁨"
            print(f"✅ 예측 요금: {pred_bill:.0f} 원, 실제 요금: {real_bill:.0f} 원, 평가: {grade}")

        elif select == "0":
            print("프로그램을 종료합니다.")
            break
        else:
            print("잘못된 번호입니다. 다시 입력하세요.")

if __name__ == "__main__":
    main()
