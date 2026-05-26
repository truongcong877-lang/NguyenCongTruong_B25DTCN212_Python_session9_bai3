order_list = ["GE001", "GE002", "GE003"]

while True:
    choice = input("""===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====
1. Hiển thị danh sách đơn hàng
2. Thêm đơn hàng mới
3. Xóa đơn hàng theo mã
4. Thoát chương trình
Nhập lựa chọn của bạn: """)
    
    match choice:
        case '1':
            if not order_list :
                print('Danh sách đơn hàng hiện đang trống')
            else:
                print('Danh sách hiện tại:')
                for i, order in enumerate(order_list):
                    print(f'{i+1}. {order}')

        case '2':
            new_order = input('Nhập mã đơn hàng mới: ')
            new_order = new_order.strip().upper()
            order_list.append(new_order)
            print(f'Đã thêm thành công mã {new_order}')

        case '3':
            delete_order = input('Nhập mã muốn xoá: ')
            delete_order = delete_order.strip().upper()
            if delete_order in order_list:
                order_list.remove(delete_order)
                print(f'Đã xoá thành công mã {delete_order}')
            else:
                print(f'Không có mã {delete_order} trong danh sách')

        case '4':
            print('Đang thoát chương trình')
            break

        case _ :
            print('Lựa chon không hợp lệ')
