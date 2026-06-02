# sau khi delivery_orders.insert(0, "GE000") thì list sẽ gồm có 5 phần tử từ GE000 -> GE004
# delivery_orders[1] = "GE002-UPDATED" sau khi chèn thêm phần tử thì index của đơn hàng này đã thay đổi nằm ở index 2
# delivery_orders.remove(3) gây ra lỗi là vì remove phải truyền vào giá trị cần xóa chứ không phải truyền vào index
# phương thức pop() có tác dụng xóa phần tử tại index muốn xóa, nếu không truyền index mặc định sẽ là xóa phần tử cuối
# transferred_order bị lỗi khi in ra là vì biến chưa được khởi tạo
# muốn lưu giá trị vừa lấy ra từ pop() thì tạo biến mới để hứng 

# Danh sách đơn hàng ban đầu
delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]

# Thêm đơn hàng mới vào cuối danh sách
delivery_orders.append("GE004")

# Chèn đơn hàng hỏa tốc vào đầu danh sách
delivery_orders.insert(0, "GE000")

# Sửa mã đơn hàng GE002 thành GE002-UPDATED
delivery_orders[2] = "GE002-UPDATED"

# Xóa đơn hàng bị khách hủy
delivery_orders.remove("GE003-CANCEL")

# Lấy đơn hàng cuối cùng ra để bàn giao cho tài xế khác
transferred_order = delivery_orders.pop()

print("Danh sách đơn hàng còn lại:", delivery_orders)
print("Đơn hàng được bàn giao:", transferred_order)