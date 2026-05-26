# BAI 4: HE THONG XET DUYET DIEU KIEN PHAU THUAT
#
# Input: tuoi, huyet ap tam thu, duong huyet.
# Output: du dieu kien hoac tu choi phau thuat kem ly do.
# Chon Flat Logic: code it thut le, de doc, bao duoc nhieu ly do tu choi.

print("=== HỆ THỐNG XÉT DUYỆT ĐIỀU KIỆN PHẪU THUẬT ===")

age_text = input("Nhập tuổi bệnh nhân: ").strip()
systolic_bp_text = input("Nhập huyết áp tâm thu (mmHg): ").strip()
blood_sugar_text = input("Nhập đường huyết (mg/dL): ").strip()

if not age_text.isdigit() or not systolic_bp_text.isdigit() or not blood_sugar_text.isdigit():
    print("Dữ liệu nhập vào không hợp lệ")
else:
    age = int(age_text)
    systolic_bp = int(systolic_bp_text)
    blood_sugar = int(blood_sugar_text)

    rejection_reasons = []

    if age >= 75:
        rejection_reasons.append("Tuổi phải dưới 75.")

    if systolic_bp < 90 or systolic_bp > 140:
        rejection_reasons.append("Huyết áp tâm thu phải nằm trong khoảng 90-140 mmHg.")

    if blood_sugar >= 150:
        rejection_reasons.append("Đường huyết phải dưới 150 mg/dL.")

    if len(rejection_reasons) == 0:
        print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT")
    else:
        print("TỪ CHỐI PHẪU THUẬT")
        print("Lý do:")

        for reason in rejection_reasons:
            print("-", reason)
