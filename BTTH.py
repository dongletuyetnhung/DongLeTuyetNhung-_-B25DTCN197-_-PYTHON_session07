from datetime import datetime
choice = 0
raw_input = "   nGuyen vaN aN  ;  2004   "
while True :
    choice = int(input("""
          ===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====
        1. Hiển thị chuỗi dữ liệu gốc
        2. Chuẩn hóa Họ tên và tính Tuổi
        3. Tạo Mã ID và Email tự động
        4. Thoát chương trình
        =====================================
        Nhập lựa chọn của bạn (1-4):
        
        """))
    if choice == 4 :
        print(" chương trình kết thúc ")
        break
    if choice == 1 :
        print(f"{raw_input}")
    elif choice == 2 :
        full_name = raw_input . split(";")
        new_name = full_name[0]. title() . strip()
        age = datetime.now().year - int(full_name[1].strip())
        print("KẾT QUẢ CHUẨN HÓA DỮ LIỆU") 
        print(f"họ và tên: {new_name}\ntuổi hiện tại: {age} ")
            
    elif choice == 3 :
        disassembly = raw_input .strip() . lower(). split() 
        Surname = disassembly[0]
        middle_name = disassembly[1]
        email = Surname[0] + middle_name[0] + disassembly[2] + "@gmail.com"
        year_of_birth = disassembly[4]
        id_code = disassembly[2] + year_of_birth[2:4]
    else :
        print("lựa chọn không hợp lệ")  