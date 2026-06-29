'''
1. Có, endpoin htai có sd Path Parameter
2. là {status}
3. biến status sẽ nhận giá trị chuỗi (string) 'pending'
4. vì trong logic xử lý hàm get_orders_by_status lập trình viên ko hề sd biến status để lọc dữ liệu mà lại tt trả về toàn bộ danh sách orders
5. dòng code khiến API bỏ qua giá trị status là: return orders ở cuối hàm

'''


from fastapi import FastAPI
app = FastAPI()
orders = [
    {"id": 1, "customer_name": "Nguyễn Văn An", "total": 250000, "status": "pending"},
    {"id": 2, "customer_name": "Trần Thị Bình", "total": 500000, "status": "paid"},
    {"id": 3, "customer_name": "Lê Văn Cường", "total": 150000, "status": "cancelled"},
    {"id": 4, "customer_name": "Phạm Thị Dung", "total": 320000, "status": "pending"}
]
@app.get("/orders/status/{status}")
def get_orders_by_status(status: str):
    valid_statuses = ['pending','paid','cancelled']
    if status not in valid_statuses:
        return {'message':'Trạng thái đơn hàng ko hợp lệ'}
    filtered_orders = [order for order in orders if order ['status'] == status]
    return filtered_orders