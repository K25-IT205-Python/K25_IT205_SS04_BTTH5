i = 1
count = 0
large_invoice = 0
total_revenue = 0
while True:

    value_invoice = int(input(f"Khách hàng {i} - Nhập giá trị hóa đơn: "))
    i += 1
    count += 1
    total_revenue += value_invoice
    if value_invoice >= 1000000:
        large_invoice += 1
    your_choice = input("Có muốn nhập tiếp không? (C/K): ")
    if your_choice == "K" or your_choice == "k":
        break
print("--- BÁO CÁO DOANH THU CUỐI NGÀY RIKKEI STORE ---")
print("Tổng số hóa đơn đã xử lý: ", count)
print("Tổng doanh thu ngày hôm nay: ", total_revenue, "VND")
print("Số hóa đơn lớn (>= 1,000,000 VND): ", large_invoice, "hóa đơn")
print("Tỷ lệ hóa đơn lớn đạt: ", f"{(large_invoice/count)*100:.2f}", "% trên tổng số đơn hàng")