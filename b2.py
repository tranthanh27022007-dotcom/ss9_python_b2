# 1. Sửa dấu () thành [] để khai báo List (thay vì Tuple)
express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]

# 2. Thêm đơn hàng mới vào cuối danh sách
# List lúc này: ["GE101", "GE102-WRONG", "GE103-CANCEL", "GE104"]
express_orders.append("GE104")

# 3. Chèn đơn hỏa tốc vào ĐẦU danh sách (index 0)
# List lúc này: ["GE100-FAST", "GE101", "GE102-WRONG", "GE103-CANCEL", "GE104"]
express_orders.insert(0, "GE100-FAST")

# 4. SỬA LỖI: Sửa đúng mã đơn "GE102-WRONG" thành "GE102-UPDATED" (phải là index 2)
# List lúc này: ["GE100-FAST", "GE101", "GE102-UPDATED", "GE103-CANCEL", "GE104"]
express_orders[2] = "GE102-UPDATED"

# 5. SỬA LỖI: Dùng remove() để xóa chính xác đơn bị hủy theo giá trị
# List lúc này: ["GE100-FAST", "GE101", "GE102-UPDATED", "GE104"]
express_orders.remove("GE103-CANCEL")

# 6. SỬA LỖI: Dùng pop(0) để lấy đúng đơn hàng đầu tiên (đơn hỏa tốc) ra giao đi
current_order = express_orders.pop(0)

# KẾT QUẢ IN RA
print("Danh sách đơn hàng còn lại:", express_orders)
print("Đơn hàng đang đi giao:", current_order)