student_records = [
    {
        "student_id": "SV001",
        "name": "Nguyễn Văn A",
        "math": 8.5,
        "physics": 7.0,
        "chemistry": 9.0
    },
    {
        "student_id": "SV002",
        "name": "Trần Thị B",
        "math": 4.0,
        "physics": 5.5,
        "chemistry": 5.0
    },
    {
        "student_id": "SV003",
        "name": "Lê Văn C",
        "math": 9.5,
        "physics": 9.0,
        "chemistry": 8.5
    }
]

def calculate_average(student):
    return (student["math"] + student["physics"] + student["chemistry"]) / 3


def display_grades(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    print("\n--- BẢNG ĐIỂM SINH VIÊN ---")
    for index, student in enumerate(records, 1):
        avg = calculate_average(student)
        
        if avg >= 8.0:
            rank = "Giỏi"
        elif 6.5 <= avg < 8.0:
            rank = "Khá"
        elif 5.0 <= avg < 6.5:
            rank = "Trung bình"
        else:
            rank = "Yếu"
            
        print(f"{index}. [{student['student_id']}] {student['name']:<15} | Toán: {student['math']} | Lý: {student['physics']} | Hóa: {student['chemistry']} | ĐTB: {avg:.2f} - {rank}")
    print("-" * 30)

# Chức năng 2
def update_student_score(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
    student_id = input("Nhập mã sinh viên cần cập nhật: ").strip().upper()
    found_student = None
    
    for student in records:
        if student["student_id"] == student_id:
            found_student = student
            break
            
    if found_student is None:
        print(f"Lỗi: Không tìm thấy sinh viên mang mã {student_id} trong hệ thống!")
        return

    print("Chọn môn học (1-Toán, 2-Lý, 3-Hóa): ")
    subject_choice = input("Lựa chọn của bạn: ").strip()
    
    if subject_choice == '1':
        subject_key = "math"
        subject_name = "Toán"
    elif subject_choice == '2':
        subject_key = "physics"
        subject_name = "Lý"
    elif subject_choice == '3':
        subject_key = "chemistry"
        subject_name = "Hóa"
    else:
        print("Lỗi: Lựa chọn môn học không hợp lệ!")
        return

    while True:
        score_input = input("Nhập điểm mới: ")
        try:
            new_score = float(score_input)
            if 0 <= new_score <= 10:
                found_student[subject_key] = new_score
                print(f">> Đã cập nhật điểm {subject_name} của sinh viên '{found_student['name']}' thành {new_score}.")
                break
            else:
                print("Lỗi: Điểm số không hợp lệ. Vui lòng nhập từ 0 đến 10!")
        except ValueError:
            print("Lỗi: Bạn phải nhập một số (VD: 8.5). Vui lòng nhập lại!")

# Chức năng 3
def generate_report(records):
    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
        
    total_students = len(records)
    passed = 0
    failed = 0
    
    for student in records:
        avg = calculate_average(student)
        if avg >= 5.0:
            passed += 1
        else:
            failed += 1
            
    pass_percent = (passed / total_students) * 100
    fail_percent = (failed / total_students) * 100
    
    print("\n--- BÁO CÁO HỌC VỤ ---")
    print(f"Tổng số sinh viên: {total_students}")
    print(f"Số lượng qua môn (ĐTB >= 5.0): {passed} sinh viên (Chiếm {pass_percent:.2f}%)")
    print(f"Số lượng trượt (ĐTB < 5.0): {failed} sinh viên (Chiếm {fail_percent:.2f}%)")
    print("-" * 25)

def find_valedictorian(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
        
    best_student = records[0]
    highest_avg = calculate_average(best_student)
    
    for student in records[1:]:
        current_avg = calculate_average(student)
        if current_avg > highest_avg:
            best_student = student
            highest_avg = current_avg
            
    print("\n--- VINH DANH THỦ KHOA ---")
    print(f" Sinh viên: {best_student['name']} (Mã: {best_student['student_id']})")
    print(f" Điểm Trung Bình: {highest_avg:.2f}")
    print(" Chúc mừng sinh viên đã đạt thành tích xuất sắc nhất khóa!")
    print("-" * 25)

def main():
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI UNIVERSITY =====")
        print("1. Xem bảng điểm và học lực")
        print("2. Cập nhật điểm thi sinh viên")
        print("3. Báo cáo thống kê (Đỗ/Trượt)")
        print("4. Tìm sinh viên Thủ khoa")
        print("5. Thoát chương trình")
        print("======================================================")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        
        match choice:
            case '1':
                display_grades(student_records)
            case '2':
                update_student_score(student_records)
            case '3':
                generate_report(student_records)
            case '4':
                find_valedictorian(student_records)
            case '5':
                print("Cảm ơn bạn đã sử dụng hệ thống!")
                break
            case _:
                print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 5.")

main()