student_list = [
    {"id": "SV001", "name": "Nguyen Van A", "math_score": 8.5, "physics_score": 7.0, "chemistry_score": 9.0 , "avg":8,"grade":"Giỏi" },
    {"id": "SV002", "name": "Tran Thi B", "math_score": 7.8, "physics_score": 8.2, "chemistry_score": 7.5, "avg":8,"grade":"Giỏi"},
    {"id": "SV003", "name": "Le Van C", "math_score": 9.2, "physics_score": 8.8, "chemistry_score": 9.5, "avg":8,"grade":"Giỏi"}
]

def display_students():
    print("\n-------------------------------------- DANH SÁCH SINH VIÊN ---------------------------------------")
    print(f"{'ID':<7} | {'Tên':<20} | {'Toán':<10} | {'Lý':<10} | {'Hóa':<10} | {'TB':<10} | {'Xếp loại':<10}")
    for student in student_list:
        print(f'{student['id']:<7} | {student['name']:<21}  | {student['math_score']:<10} | {student['physics_score']:<10} | {student['chemistry_score']:<10} | {student['avg']:<10} | {student['grade']:<10}')

def add_student(sutudent_list):
    while True:
        id_student = input('Mời bạn nhập mã sinh viên: ')
        name_student = input('Mòi bạn nhập tên sinh viên: ')
        math_score = float(input('Mời bạn nhập điểm toán: '))
        physics_score = float(input('Mời bạn nhập điểm lý: '))
        chemistry_score = float(input('Mời bạn nhập điểm hoá: '))
        if id_student and name_student and math_score and physics_score and chemistry_score:
            new_student ={
                "id": id_student, "name": name_student, "math_score": math_score, "physics_score": physics_score, "chemistry_score": chemistry_score
            }
            student_list.append(new_student)
            print('Đã thêm sinh viên thành công')
            break
        else:
            print('Thông tin sinh viên không đúng định dạng')
 
def main():
    while True:
        choice = input('''
            1.Hiển thị danh sách sinh viên 
            2.Tiếp nhận sinh viên
            3.Cập nhật kết quả học tập
            4.Xoá sinh viên
            5.Tìm kiếm sinh viên
            6.Thống kê điểm trung bình
            7.Phân loại học lực 
            8.Thoát 
            Mời bạn nhập lựa chọn 1-8: ''')
        match choice:
            case '1':
                display_students()
            case '2':
                add_student()
            case '3':
                pass
            case '8':
                print('     Thoát chường trình')
                break
            case _:
                print('     Lựa chọn sai mời bạn nhập lại')

main()