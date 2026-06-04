# Danh sách chẩn đoán hiện tại
patient_diagnoses = ["Sốt Xuất Huyết"]

def add_diagnosis(raw_diagnosis, current_list):
    # Chuẩn hóa chuỗi bằng cách gán lại kết quả sau khi xử lý
    normalized_diagnosis = raw_diagnosis.strip().title()
    
    # Sử dụng append để thêm nguyên vẹn một phần tử vào list
    current_list.append(normalized_diagnosis)
    return current_list

# Dữ liệu bác sĩ nhập vào
new_diagnosis = "  viEm phE QUan  "

# Xử lý và cập nhật hồ sơ
updated_diagnoses = add_diagnosis(new_diagnosis, patient_diagnoses)

# In kết quả
print("Hồ sơ bệnh án (Các chẩn đoán):", updated_diagnoses)

# chuỗi là ko thay đổi, ko sửa
# cách sửa là cần gán giá trị trả về vào biến
# em tra mạng: Phương thức extend() hoạt động như thế nào?
#extend() yêu cầu một đối tượng có thể lặp (iterable). Khi truyền một chuỗi vào extend(), Python coi chuỗi đó là một tập hợp các ký tự và sẽ lấy từng ký tự một để thêm vào danh sách. Đó là lý do tại sao tên bệnh bị "vỡ vụn" thành 'v', 'i', 'E', 'm'...
# khắc phục lỗi, ta cần dùng append
