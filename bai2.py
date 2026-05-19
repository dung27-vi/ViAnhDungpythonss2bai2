print("--- KIOSK KIỂM TRA ĐIỀU KIỆN HIẾN MÁU ---")
donor_age = int(input("Nhập số tuổi của bạn: "))
donor_weight = float(input("Nhập cân nặng của bạn (kg): "))

if donor_age >= 18 and donor_weight >= 50:
    print("\nKết quả: ĐỦ ĐIỀU KIỆN")
    print("Mời bạn tiến vào khu vực lấy máu.")

elif donor_age < 18 and donor_weight < 50:
    print("\nKết quả: KHÔNG ĐỦ ĐIỀU KIỆN")
    print("Lý do: Bạn chưa đủ 18 tuổi và chưa đạt mức cân nặng tối thiểu (50kg).")

elif donor_age < 18:
    print("\nKết quả: KHÔNG ĐỦ ĐIỀU KIỆN")
    print("Lý do: Bạn chưa đủ tuổi hiến máu (Yêu cầu từ đủ 18 tuổi trở lên).")

elif donor_weight < 50:
    print("\nKết quả: KHÔNG ĐỦ ĐIỀU KIỆN")
    print("Lý do: Bạn chưa đạt mức cân nặng tối thiểu (Yêu cầu từ 50kg trở lên).")

    