from fastapi import FastAPI
app = FastAPI()
students = ["An", "Binh", "Cuong"]
@app.get("/getStudents")
def get_students():
    return "Danh sach sinh vien: " + str(students)

# 1. Phân tích lỗi
# Khi gọi endpoint /getStudents, chương trình trả về gì?
# -> Trả về một chuỗi (string): "Danh sach sinh vien: ['An', 'Binh', 'Cuong']"
# Vì sao Frontend không đọc được dữ liệu?
# -> Vì Frontend mong nhận được dữ liệu JSON (List hoặc Object), nhưng API lại trả về một chuỗi (string)
# Vì sao không nên dùng str(students)?
# -> Vì str() chuyển danh sách thành văn bản, làm mất định dạng JSON mà API cần trả về
# FastAPI có tự chuyển List sang JSON không?
# -> Có. Nếu trả về List hoặc Dictionary, FastAPI sẽ tự động chuyển thành JSON
# Endpoint hiện tại có đúng chuẩn RESTful không?
# -> Không. Endpoint "/getStudents" chứa động từ "get", không đúng quy ước RESTful
# Endpoint nên đặt là gì?
# -> /students
# HTTP Method nào dùng để lấy dữ liệu?
# -> GET
# 2. Sửa lỗi
from fastapi import FastAPI
app = FastAPI()
students = ["An","Binh","Cuong"]
@app.get("/students")
def get_students():
    return students
