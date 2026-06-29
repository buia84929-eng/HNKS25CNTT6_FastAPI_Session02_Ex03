from fastapi import FastAPI

bai3 = FastAPI()

students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"}
]

@bai3.get("/students/active")
def get_active_students():
    active_students = []

    for student in students:
        if student["status"] == "active":
            active_students.append(student)

    if len(active_students) == 0:
        return {
            "message": "Không có sinh viên đang học",
            "data": []
        }

    return {
        "message": "Danh sách sinh viên đang học",
        "data": active_students
    }

# input là danh sách sinh viên students, có các thông tin : id, name và status

# output là API trả về danh sách các sinh viên có trạng thái "active"

# điều kiện :status == "active"

# Nhận request GET /students/active
# Duyệt qua danh sách students
# Lọc các sinh viên có status = "active"
# Nếu có dữ liệu thì trả về message và data
# Nếu không có dữ liệu thì trả về thông báo "Không có sinh viên đang học" và data là danh sách rỗng