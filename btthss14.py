grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]

def display_grades(book):
    print("--- BẢNG ĐIỂM HỌC SINH ---")
    print("Mã SV | Tên Học Sinh        | Điểm Toán | Điểm Anh | ĐTB")
    print("-----------------------------------------------------------------------")
    for sv in book:
        math_score, english_score = sv["info"]
        avg = (math_score + english_score) / 2
        print(f"{sv['id']:5} | {sv['name']:18} | {math_score:<9} | {english_score:<9} | {avg:.2f}")
    print("-----------------------------------------------------------------------")

def add_student(book):
    new_id = input("Nhập mã học sinh mới: ")
    for sv in book:
        if sv["id"] == new_id:
            print(f"Lỗi: Mã học sinh {new_id} đã tồn tại! Vui lòng nhập mã khác.")
            return
    new_name = input("Nhập tên học sinh: ")
    math_score = float(input("Nhập điểm Toán: "))
    english_score = float(input("Nhập điểm Anh: "))
    book.append({"id": new_id, "name": new_name, "info": (math_score, english_score)})
    print(f"Thành công: Đã thêm học sinh {new_id} vào hệ thống!")

def update_scores(book):
    update_id = input("Nhập mã học sinh cần cập nhật: ")
    for sv in book:
        if sv["id"] == update_id:
            math_score = float(input("Nhập điểm Toán mới: "))
            english_score = float(input("Nhập điểm Anh mới: "))
            sv["info"] = (math_score, english_score)
            print(f"Thành công: Đã cập nhật điểm cho học sinh {update_id}!")
            return
    print(f"Lỗi: Không tìm thấy học sinh {update_id}!")

def delete_student(book):
    delete_id = input("Nhập mã học sinh cần xóa: ")
    for sv in book:
        if sv["id"] == delete_id:
            book.remove(sv)
            print(f"Thành công: Đã xóa hồ sơ học sinh {delete_id} khỏi hệ thống!")
            return
    print(f"Lỗi: Không tìm thấy học sinh {delete_id}!")

def main():
    while True:
        print("=== HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===")
        print("1. Xem bảng điểm học sinh")
        print("2. Thêm hồ sơ học sinh mới")
        print("3. Cập nhật điểm số")
        print("4. Xóa hồ sơ học sinh")
        print("5. Thoát chương trình")
        print("================================")
        choice = input("Chọn chức năng (1-5): ")
        if choice == "1":
            display_grades(grade_book)
        elif choice == "2":
            add_student(grade_book)
        elif choice == "3":
            update_scores(grade_book)
        elif choice == "4":
            delete_student(grade_book)
        elif choice == "5":
            print("Cảm ơn bạn đã sử dụng hệ thống. Hẹn gặp lại!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại.")

main()
