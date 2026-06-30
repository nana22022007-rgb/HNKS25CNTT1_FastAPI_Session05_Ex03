"""
1. Phân tích bài toán
Input API nhận là gì?
API POST /registrations nhận dữ liệu JSON gồm:
student_id: mã học viên cần đăng ký.
course_id: mã khóa học muốn đăng ký.

Output khi thành công trả về gì?
Trả về thông tin phiếu đăng ký vừa được tạo.
Mã trạng thái: 201 Created.

Output khi thất bại trả về gì?
Thông báo lỗi phù hợp với từng trường hợp:
Học viên không tồn tại.
Khóa học không tồn tại.
Học viên đã đăng ký khóa học này.
Khóa học đã đủ sĩ số.

2. Đề xuất giải pháp
Nhận dữ liệu từ Request Body.
Kiểm tra student_id có tồn tại trong danh sách học viên hay không.
Kiểm tra course_id có tồn tại trong danh sách khóa học hay không.
Kiểm tra học viên đã đăng ký khóa học đó trước đây chưa.
Đếm số lượng học viên đã đăng ký khóa học và so sánh với sức chứa (capacity).
Nếu tất cả điều kiện đều hợp lệ, tạo phiếu đăng ký mới với ID mới.
Thêm phiếu đăng ký vào danh sách registrations.
Trả về phiếu đăng ký vừa tạo cùng mã trạng thái 201 Created.
"""

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

students = [
    {"id": 1, "name": "Nguyen Van A"},
    {"id": 2, "name": "Tran Thi B"},
    {"id": 3, "name": "Le Van C"}
]
courses = [
    {"id": 1, "name": "FastAPI Basic", "capacity": 2},
    {"id": 2, "name": "Python OOP", "capacity": 2}
]
registrations = [
    {"id": 1, "student_id": 1, "course_id": 1},
    {"id": 2, "student_id": 2, "course_id": 1}
]

class registration(BaseModel):
    student_id: int
    courses_id: int

@app.post("/registrations")
def post_registrations(registration = registration):
    flag = True
    for s in students:
        if s['id'] == registration.student_id:
            flag = False
            break
    
    for c in courses:
        if c['id'] == registration.courses_id:
            flag = False
            break

    if flag == False:
        return{
            "detail": "Student already registered this course"
        }
    
    total_coure_1 = sum(1 for r in registrations if r['course_id'] == 1)
    total_coure_2 = sum(1 for r in registrations if r['course_id'] == 2)

    if total_coure_1 > courses[0]['capacity']:
        return {
            "detail": "Course is full"
        }
    
    if total_coure_2 > courses[1]['capacity']:
        return {
            "detail": "Course is full"
        }
    
    registrations.append(registration)

    



    
