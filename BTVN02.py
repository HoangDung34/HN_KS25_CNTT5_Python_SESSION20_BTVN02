'''
1. Phân tích lỗi
    1.1. Giải thích chi tiết lỗi IndexError: tuple index out of range ở dòng r = p[2]. Tại sao đối với "Levi" thì dòng code này chạy được, nhưng đến "SofM" thì lại sập?
        do sofM chỉ có 2 phần tử nên r = p[2] không tồn tại gây ra lỗi IndexError

    1.2. Giả sử ban tổ chức sửa lại dữ liệu của "SofM" thành ("SofM", 150, 2800) để chương trình chạy tiếp. Khi vòng lặp chạy đến "Optimus", chương trình sẽ sập ở dòng nào? Tên của lỗi (Exception) in ra trên Console lúc này sẽ là gì? (Gợi ý: chú ý hàm int()).
        Optimus gây lỗi valueError do dữ liệu "N/A" không phải là số nguyên hợp lệ

    1.3. Kỹ năng Debug: Nếu bạn chèn thêm lệnh print("Đang xử lý:", p) vào ngay dưới dòng for p in ds:, nó sẽ giúp ích gì cho bạn trong việc tìm ra nguyên nhân gây lỗi trước khi chương trình sập?
        thêm lệnh print("Đang xử lý:", p) sẽ in ra thêm dòng Đang xử lý: ('SofM', 150) rồi sập chương trình như vậy ta biết được đến "sofM" bị lỗi

    1.4. Đánh giá về cách đặt tên biến ds, p, t, m, r, b. Theo chuẩn Clean Code, bạn nên đổi tên các biến này thành gì?
        Tên ban đầu đặt không rõ là biến về cái gì
        Đổi tên biến:
            ds - list
            p - report
            t - name
            m - match
            r - mmr
            b - bonus
'''


# Dữ liệu từ API: (Tên, Số trận, MMR)
list = [
    ("Levi", 120, 2500),      # Dữ liệu chuẩn
    ("SofM", 150),            # Lỗi API: Bị thiếu mất trường MMR (Tuple chỉ có 2 phần tử)
    ("Optimus", 100, "N/A")   # Lỗi dữ liệu: Điểm MMR bị ghi chữ "N/A"
]

def calculate_bonus(matches, mmr):
    return (matches * 10) + (mmr * 0.5)

# Hàm xử lý dồn cục, không có cơ chế bẫy lỗi
def process(ds):
    print("--- BẢNG TÍNH THƯỞNG RP ---")
    for report in list:
        name = report[0]
        try:
            match = report[1]
            mmr = report[2]  # Lấy điểm MMR
            
            # Tính toán tiền thưởng
            bonus = (match * 10) + (int(mmr) * 0.5)
            print("Tuyển thủ", name, "nhận được", bonus, "RP")
        except IndexError:
            print(f"Tuyển thủ {name}: Lỗi - Hồ sơ bị thiếu thông tin!")
            continue

        except ValueError:
            print(f"Tuyển thủ {name}: Lỗi - Dữ liệu MMR không hợp lệ!")
            continue

# Chạy hệ thống
process(list)