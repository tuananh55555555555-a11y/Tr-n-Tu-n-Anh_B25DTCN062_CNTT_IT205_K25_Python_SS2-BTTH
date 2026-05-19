import datetime

full_ten = str(input("Nhập tên bệnh nhân: "))
birth_nam = int(input("Nhập năm sinh: "))
sick_ngay = int(input("Số ngày bị bệnh: "))
temp = float(input("Nhập nhiệt độ cơ thể (ºC): "))
fee = int(input("Nhập chi phí khám: "))

nam_hien_tai = datetime.now().year

if birth_nam < 1900 or birth_nam > nam_hien_tai:
    print("Năm sinh phải nằm trong khoảng hợp lệ (1900 → năm hiện tại)")
elif sick_ngay < 0:
    print("Số ngày bị bệnh ≥ 0")
elif temp < 30 or temp > 45:
    print("N Nhiệt độ nằm trong khoảng 30 → 45ºC")
elif fee <= 0:
    print("Chi phí khám > 0")
elif full_ten == "":
    print("Tên không được để trống")
else:
    patient_tuoi = nam_hien_tai - birth_nam
    phu_fee = fee * 0.1
    total_phi = phu_fee + fee 
    
    # Phân loại tình trạng sức khỏe 
    if temp > 38 and sick_ngay > 3:
        phan_loai = "Nguy hiểm"
    elif temp > 38:
        phan_loai = "Sốt cao"
    elif temp > 37.5:
        phan_loai = "Sốt nhẹ"
    else:
        phan_loai = "Bình thường"
        
    # Đánh giá mức độ ưu tiên (nested if)
    if phan_loai == "Nguy hiểm":
        if patient_tuoi > 60:
            priority = "Cấp cứu"
        else:
            priority = "Ưu tiên cao"
    else:
        priority = "Bình thường"
        
    # Đánh giá mức chi phí toán tử 3 ngôi 
    muc_chi_phi = "cao" if total_phi > 500000 else "thấp"
    
print("--- KẾT QUẢ ---")
print(f"Tên: {full_ten}")
print(f"Tuổi: {patient_tuoi}")
print(f"Nhiệt độ: {temp} ºC")
print(f"Số ngày bệnh: {sick_ngay} \n")
print(f"Tình trạng: {phan_loai}")
print(f"Mức độ ưu tiên: {priority} \n")
print(f"Tổng chi phí: {total_phi}")
print(f"Mức chi phí: {muc_chi_phi}")