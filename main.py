# =====================================================================
# PHẦN 1: THIẾT KẾ KIẾN TRÚC ROUTING (BẢNG THIẾT KẾ API)
# - Chủ đề lựa chọn: Quản lý sản phẩm (Products Management)
# 
# +--------+--------------------+-------------------------------------+
# | Method | Endpoint           | Mục đích                            |
# +--------+--------------------+-------------------------------------+
# | GET    | /products          | Lấy danh sách toàn bộ sản phẩm      |
# | GET    | /products/detail   | Xem chi tiết một sản phẩm           |
# | POST   | /products          | Thêm mới một sản phẩm               |
# | PUT    | /products          | Cập nhật thông tin sản phẩm         |
# | DELETE | /products          | Xóa một sản phẩm                    |
# | GET    | /products/summary  | Xem báo cáo thống kê kho hàng      |
# | GET    | /products/latest   | [Sáng tạo] Lấy sản phẩm mới nhập    |
# | GET    | /products/discounts| [Sáng tạo] Lấy sản phẩm đang giảm giá|
# +--------+--------------------+-------------------------------------+
# =====================================================================

from fastapi import FastAPI

app = FastAPI()

# Giả lập database danh sách sản phẩm
products_db = [
    {"id": 1, "name": "Laptop Gaming", "price": 25000000, "stock": 15, "is_discount": True},
    {"id": 2, "name": "Chuột Không Dây", "price": 500000, "stock": 40, "is_discount": False},
    {"id": 3, "name": "Bàn Phím Cơ", "price": 1200000, "stock": 0, "is_discount": True}
]


# ---------------------------------------------------------------------
# PHẦN 2: TRIỂN KHAI CODE (6 ENDPOINT CHÍNH)

# 1. Xem danh sách sản phẩm
@app.get("/products")
def get_all_products():
    return {
        "message": "Lấy danh sách sản phẩm thành công",
        "data": products_db
    }

# 2. Xem chi tiết sản phẩm (Demo phần tử đầu tiên do chưa học Path Parameter)
@app.get("/products/detail")
def get_product_detail():
    return {
        "message": "Lấy chi tiết sản phẩm thành công",
        "data": products_db[0]
    }

# 3. Thêm mới sản phẩm
@app.post("/products")
def create_product():
    return {
        "message": "Thêm mới sản phẩm thành công",
        "data": {"id": 4, "name": "Tai Nghe Gaming", "price": 850000, "stock": 20, "is_discount": False}
    }

# 4. Cập nhật thông tin sản phẩm
@app.put("/products")
def update_product():
    return {
        "message": "Cập nhật thông tin sản phẩm thành công",
        "data": {"id": 1, "name": "Laptop Gaming ASUS", "price": 24500000, "stock": 12, "is_discount": True}
    }

# 5. Xóa sản phẩm
@app.delete("/products")
def delete_product():
    return {
        "message": "Xóa sản phẩm thành công",
        "data": None
    }

# 6. Xem thống kê trạng thái tổng quan kho hàng
@app.get("/products/summary")
def get_products_summary():
    total_products = len(products_db)
    out_of_stock = len([p for p in products_db if p["stock"] == 0])
    return {
        "message": "Lấy thống kê kho hàng thành công",
        "data": {
            "total_items": total_products,
            "out_of_stock_items": out_of_stock
        }
    }


# ---------------------------------------------------------------------
# PHẦN 3: ENDPOINT MỞ RỘNG (SÁNG TẠO)

# 7. Lấy danh sách các sản phẩm mới về (Latest)
@app.get("/products/latest")
def get_latest_products():
    # Giả lập trả về sản phẩm được thêm vào cuối cùng
    return {
        "message": "Lấy danh sách sản phẩm mới nhất thành công",
        "data": [products_db[-1]]
    }

# 8. Lọc các sản phẩm đang có chương trình giảm giá (Discounts)
@app.get("/products/discounts")
def get_discount_products():
    discounted = [p for p in products_db if p["is_discount"] is True]
    return {
        "message": "Lấy danh sách sản phẩm đang giảm giá thành công",
        "data": discounted
    }