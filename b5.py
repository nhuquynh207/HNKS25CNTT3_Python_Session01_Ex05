# (1) Thiết kế kiến trúc & Luồng dữ liệu
# Thiết kế dữ liệu
# patient_name      -> Ho ten benh nhan      -> str
# patient_id        -> Ma benh nhan          -> str
# patient_age       -> Tuoi                  -> int
# body_temperature  -> Nhiet do co the       -> float
# heart_rate        -> Nhip tim              -> int
# body_weight       -> Can nang              -> float
# blood_pressure    -> Huyet ap              -> str

# Luồng chương trình
# 1. Hien thi loi chao
# 2. Thu thap du lieu
# 3. Ep kieu du lieu
# 4. In phieu kham
# 5. In system log

# Triển khai code

print("===== KIOSK Y Tế =====")

patient_name = input("Nhập họ tên (VD: Nguyen Van A): ")
patient_id = input("Nhập mã bệnh nhân (VD: BN001): ")
patient_age = input("Nhập tuổi (VD: 25): ")
body_temperature = input("Nhập nhiệt độ (VD: 36.5): ")
heart_rate = input("Nhập nhịp tim (VD: 72): ")
body_weight = input("Nhập cân nặng (VD: 55.5): ")
blood_pressure = input("Nhập huyết áp (VD: 120/80): ")

patient_age = int(patient_age)
body_temperature = float(body_temperature)
heart_rate = int(heart_rate)
body_weight = float(body_weight)

print("\n===== Phiếu khám bệnh =====")

print("Họ tên:", patient_name)
print("Mã BN:", patient_id)
print("Tuổi:", patient_age)
print("Nhiệt độ:", body_temperature)
print("Nhịp tim:", heart_rate)
print("Cân nặng:", body_weight)
print("Huyết áp:", blood_pressure)

print("\n===== Log hệ thống =====")

print("patient_name:", type(patient_name))
print("patient_id:", type(patient_id))
print("patient_age:", type(patient_age))
print("body_temperature:", type(body_temperature))
print("heart_rate:", type(heart_rate))
print("body_weight:", type(body_weight))
print("blood_pressure:", type(blood_pressure))