from datetime import datetime

# Lấy năm hiện tại
current_year = datetime.now().year

# =========================
# NHẬP THÔNG TIN BỆNH NHÂN
# =========================

name = input("Nhập tên bệnh nhân: ")
birth_year = int(input("Nhập năm sinh: "))
sick_days = int(input("Nhập số ngày bị bệnh: "))
temperature = float(input("Nhập nhiệt độ cơ thể: "))
medical_fee = float(input("Nhập chi phí khám: "))

# =========================
# KIỂM TRA DỮ LIỆU HỢP LỆ
# =========================

if (
    name == "" or
    birth_year < 1900 or birth_year > current_year or
    sick_days < 0 or
    temperature < 30 or temperature > 45 or
    medical_fee <= 0
):
    print("Dữ liệu không hợp lệ!")
    exit()

# =========================
# TÍNH TOÁN THÔNG TIN
# =========================

# Tính tuổi
age = current_year - birth_year

# Tính phụ phí 10%
extra_fee = medical_fee * 0.10

# Tổng chi phí
total_fee = medical_fee + extra_fee

# =========================
# PHÂN LOẠI TÌNH TRẠNG
# =========================

if temperature > 38 and sick_days > 3:
    health_status = "Nguy hiểm"

elif temperature > 38:
    health_status = "Sốt cao"

elif temperature > 37.5:
    health_status = "Sốt nhẹ"

else:
    health_status = "Bình thường"

# =========================
# ĐÁNH GIÁ MỨC ĐỘ ƯU TIÊN
# =========================

if health_status == "Nguy hiểm":

    if age > 60:
        priority = "Cấp cứu"
    else:
        priority = "Ưu tiên cao"

else:
    priority = "Bình thường"

# =========================
# ĐÁNH GIÁ MỨC CHI PHÍ
# =========================

cost_level = "Cao" if total_fee > 500000 else "Thấp"

# =========================
# HIỂN THỊ KẾT QUẢ
# =========================

print("\n===== KẾT QUẢ ĐÁNH GIÁ =====")

print("Tên bệnh nhân:", name)
print("Tuổi:", age)
print("Số ngày bị bệnh:", sick_days)
print("Nhiệt độ:", temperature)

print("Tình trạng sức khỏe:", health_status)
print("Mức độ ưu tiên:", priority)

print("Chi phí khám:", medical_fee)
print("Phụ phí:", extra_fee)
print("Tổng chi phí:", total_fee)

print("Mức chi phí:", cost_level)