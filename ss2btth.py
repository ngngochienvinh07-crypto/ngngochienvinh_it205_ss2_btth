from datetime import datetime

# Nhập dữ liệu
name = input("Nhập tên bệnh nhân: ").strip()
birth_year = int(input("Nhập năm sinh: "))
days_sick = int(input("Nhập số ngày bị bệnh: "))
temperature = float(input("Nhập nhiệt độ cơ thể: "))
cost = float(input("Nhập chi phí khám: "))

# Năm hiện tại
current_year = datetime.now().year

# Kiểm tra dữ liệu hợp lệ
if (name == "" or
    birth_year < 1900 or birth_year > current_year or
    days_sick < 0 or
    temperature < 30 or temperature > 45 or
    cost <= 0):

    print("LỖI: Dữ liệu không hợp lệ!")
else:
    # Tính tuổi
    age = current_year - birth_year

    # Tính phụ phí và tổng chi phí
    surcharge = cost * 0.1
    total_cost = cost + surcharge

    # Phân loại tình trạng
    if temperature > 38 and days_sick > 3:
        status = "Nguy hiểm"
    elif temperature > 38:
        status = "Sốt cao"
    elif temperature > 37.5:
        status = "Sốt nhẹ"
    else:
        status = "Bình thường"

    # Đánh giá ưu tiên (Nested if)
    if status == "Nguy hiểm":
        if age > 60:
            priority = "Cấp cứu"
        else:
            priority = "Ưu tiên cao"
    else:
        priority = "Bình thường"

    # Đánh giá mức chi phí (toán tử 3 ngôi)
    cost_level = "Cao" if total_cost > 500000 else "Thấp"

    # In kết quả
    print("\n--- KẾT QUẢ ---")
    print("Tên bệnh nhân:", name)
    print("Tuổi:", age)
    print("Tình trạng:", status)
    print("Mức ưu tiên:", priority)
    print("Phụ phí:", surcharge)
    print("Tổng chi phí:", total_cost)
    print("Mức chi phí:", cost_level)