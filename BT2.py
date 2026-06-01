# Phân tích và thiết kế giải pháp 
# Phân tích Output 
# Chức năng 1 : Thêm bài hát
# Input : Tên bài hát (str), Lựa chọn cách thêm (str: "1" hoặc "2"), Số thứ tự chèn nếu chọn cách 2 (str)
# Output : Thông báo thêm thành công, Số lượng bài hát hiện tại trong playlist 

# Chức năng  2: Xem danh sách 
# Input : Không có (đọc dữ liệu từ biến playlist)
# Output : In danh sách kèm theo số thứ tự tăng dần (1,2,3...) hoặc thông báo trống 

# Chức năng 3 : Xóa bài hát
# Input : Lựa chọn cách xóa (str: "1" hoặc "2"), Tên bài hát cần xóa hoặc Số thứ tự cần xóa 
# Output : Thông báo "Đã xóa bài hát khỏi danh sách hoặc báo lỗi không tồn tại/vị trí sai"
 
# Chức năng 4 : Sắp xếp/Trích xuất 
# Input : Lựa chọn hành động (str: "1" hoặc "2")
# Output: 
#   - Hành động 1 : Playlist được sắp xếp lại 
#   - Hành động 2 : In ra tối đa 3 bài đầu tiên 
 
# Chức năng 5 : Thoát chương trình 
# Input : Giá trị "5"
# Output : Chuỗi thông báo kết thúc chương trình 
 
# Giải pháp 
# Sử dụng một list lưu trữ các chuỗi (string) tên bài hát : playlist = []
# Quản lý vị trí : Danh sách bắt đầu từ số 1 , chuyển đổi sang chỉ số lập trình: index = vị trí - 1
# Bắt bẫy dữ liệu : Sử dụng .isdigit() để chặn ký tự chữ, đặc biệt và số âm khi chọn menu/nhập số thứ tự 
# Sử dụng continue để quay lại menu chính khi phát hiện lỗi nhập liệu

playlist = []

while True:
    print("\n" + "="*20 + " SPOTIFY PLAYLIST MANAGEMENT " + "="*20)
    print("1. Thêm bài hát vào danh sách phát")
    print("2. Xem danh sách phát")
    print("3. Xóa bài hát khỏi danh sách")
    print("4. Sắp xếp và trích xuất danh sách")
    print("5. Thoát chương trình")
    print("="*69)
    
    choice = input(" Nhập lựa chọn của bạn (1 đến 5): ").strip()
    
    if choice not in ["1", "2", "3", "4", "5"]:
        print(" Lựa chọn không hợp lệ, vui lòng nhập số nguyên từ 1 đến 5.")
        continue
    
    
    if choice == "1":
        song_name = input("Nhập tên bài hát muốn thêm: ").strip()
        if song_name == "":
            print(" Tên bài hát không được để trống!")
            continue
            
        print("\n--- Chọn cách thêm bài hát ---")
        print("1. Thêm bài hát vào cuối danh sách")
        print("2. Chèn bài hát vào vị trí chỉ định")
        sub_choice_1 = input("Nhập lựa chọn (1-2): ").strip()
        
        if sub_choice_1 not in ["1", "2"]:
            print(" Lựa chọn không hợp lệ, vui lòng nhập số nguyên.")
            continue
            
        if sub_choice_1 == "1":
            playlist.append(song_name)
            print(f" Đã thêm bài hát '{song_name}' vào cuối danh sách.")
            print(f" Số lượng bài hát hiện tại: {len(playlist)}")
            
        elif sub_choice_1 == "2":
            pos_str = input(f"Nhập số thứ tự muốn chèn (Từ 1 đến {len(playlist)+1}): ").strip()
            
            if not pos_str.isdigit():
                print(" Vị trí không hợp lệ.")
                continue
            
            pos = int(pos_str)
            if pos < 1 or pos > len(playlist) + 1:
                print(" Vị trí không hợp lệ.")
                continue
                
            playlist.insert(pos - 1, song_name)
            print(f" Đã chèn thành công bài hát '{song_name}' vào vị trí số {pos}.") 
            print(f" Số lượng bài hát hiện tại: {len(playlist)}")
            
   
    elif choice == "2":
        if not playlist:
            print(" Danh sách phát hiện đang trống!")
            continue
        
        print("\n" + "="*15 + " Danh sách phát của bạn " + "="*15)
        for i in range(len(playlist)):
            print(f"{i + 1}. {playlist[i]}")
            
  
        print("="*54)
            
    
    elif choice == "3":
        if not playlist:
            print(" Danh sách phát hiện đang trống!")
            continue
        
        print("\n--- CHỌN CÁCH XÓA BÀI HÁT ---")
        print("1. Xóa theo tên bài hát")
        print("2. Xóa theo số thứ tự (vị trí)")
        sub_choice_3 = input("Nhập lựa chọn (1-2): ").strip()
        
        if sub_choice_3 not in ["1", "2"]:
            print(" Lựa chọn không hợp lệ, vui lòng nhập số nguyên.")
            continue
            
        if sub_choice_3 == "1":
            del_name = input("Nhập chính xác tên bài hát muốn xóa: ").strip()
            
            if del_name not in playlist:
                print(" Không tìm thấy bài hát trong danh sách phát.")
                continue
            playlist.remove(del_name)
            print(f" Đã xóa bài hát '{del_name}' khỏi danh sách.")
            
        elif sub_choice_3 == "2":
            del_pos_str = input(f"Nhập số thứ tự bài hát muốn xóa (từ 1 đến {len(playlist)}): ").strip()
            
            if not del_pos_str.isdigit():
                print(" Vị trí không hợp lệ.")
                continue
                
            del_pos = int(del_pos_str)
            if del_pos < 1 or del_pos > len(playlist):
                print(" Vị trí không hợp lệ.")
                continue
                
            
            saved_name = playlist.pop(del_pos - 1)
            print(f" Đã xóa bài hát '{saved_name}' khỏi danh sách.")
            
    
    elif choice == "4":
        if not playlist:
            print("❌ Danh sách phát hiện đang trống!")
            continue
        
        print("\n--- CHỌN THAO TÁC MỞ RỘNG ---")
        print("1. Sắp xếp danh sách theo bảng chữ cái (A-Z)")
        print("2. Nghe thử 3 bài hát đầu tiên")
        sub_choice_4 = input("Nhập lựa chọn (1-2): ").strip()
        
        if sub_choice_4 not in ["1", "2"]:
            print(" Lựa chọn không hợp lệ, vui lòng nhập số nguyên.")
            continue
            
        if sub_choice_4 == "1":
            playlist.sort()
            print(" Đã sắp xếp danh sách phát theo bảng chữ cái thành công!")
            
        elif sub_choice_4 == "2":
            print("\n Đang nghe thử các bài hát đầu tiên:")
            limit = 3
            if len(playlist) < 3:
                limit = len(playlist)
                
            for i in range(limit):
                print(f"   Bài {i + 1}: {playlist[i]}")

   
    elif choice == "5":
        print(" Cảm ơn bạn đã sử dụng dịch vụ. Tạm biệt!")
        break