# Dựa vào định nghĩa hàm ban đầu: def calculate_final_price(price, discount, shipping_fee):
# Khi gọi hàm: calculate_final_price(100000, 15000, 0.1)
# Giá trị 15000 đang bị gán sai cho tham số discount (Tỉ lệ giảm giá).
# Giá trị 0.1 đang bị gán sai cho tham số shipping_fee (Phí giao hàng).

# Công thức gốc trong hàm là: total = price - (price * discount) + shipping_feeKhi bị truyền sai tham số, phép tính thực tế mà Python thực hiện sẽ là:$$\text{total} = 100000 - (100000 \times 15000) + 0.1$$Giải thích phép nhân: Thay vì lấy giá gốc nhân với số thập phân thể hiện phần trăm giảm giá ($100000 \times 0.1$), hệ thống lại lấy giá gốc nhân với $15000$ ($100000 \times 15000 = 1,500,000,000$).Vì số tiền "được giảm" lên tới 1.5 tỷ, lấy 100,000 trừ đi số này sẽ khiến kết quả bị âm nặng, cụ thể là -1499999999.9.

# Lỗi xảy ra vì bạn đang cố thực hiện phép cộng giữa hai kiểu dữ liệu không đồng nhất: một giá trị kiểu NoneType (không có giá trị) và một số nguyên kiểu int (5000). Python không cho phép dùng toán tử + giữa None và số.

# Biến order_total đang mang giá trị None.
# Tại sao: Vì bên trong hàm calculate_final_price, lập trình viên chỉ sử dụng lệnh print() để hiển thị kết quả ra màn hình mà không có câu lệnh return để trả kết quả về. Trong Python, nếu một hàm kết thúc mà không gặp lệnh return, nó sẽ mặc định trả về giá trị None. Do đó, khi gán kết quả của hàm vào order_total, biến này nhận giá trị None.

# print(total): Chỉ có nhiệm vụ hiển thị giá trị của biến total lên màn hình Console cho người dùng đọc. Nó không lưu trữ lại giá trị đó cho chương trình, và các câu lệnh bên ngoài hàm không thể tái sử dụng kết quả này để tính toán tiếp.
# return total: Có nhiệm vụ trả lại giá trị của biến total ra ngoài phạm vi của hàm. Nó cho phép nơi gọi hàm có thể hứng lấy giá trị này, lưu vào một biến khác (ví dụ: order_total) để tiếp tục thực hiện các phép tính logic hoặc xử lý khác.

# Xóa bỏ hoặc thay thế lệnh print() cuối hàm bằng lệnh return total để trả giá trị về cho biến nhận.
# Khi gọi hàm, phải truyền các đối số đúng thứ tự đã định nghĩa (price trước, rồi đến discount, cuối cùng là shipping_fee).



# Hàm tính tổng tiền đơn hàng
def calculate_final_price(price, discount, shipping_fee):
    total = price - (price * discount) + shipping_fee
    print("Đã tính xong tổng tiền:", total)
    return total
    # Hàm đang kết thúc tại đây

# Đơn hàng mua áo thun: Giá 100000, giảm giá 10% (0.1), phí ship 15000
# Gọi hàm để tính tiền
order_total = calculate_final_price(100000, 0.1, 15000)

# Hệ thống cộng thêm 5000 phí đóng gói vào tổng tiền đơn hàng
final_payment = order_total + 5000.0

print("Khách hàng cần thanh toán:", final_payment)