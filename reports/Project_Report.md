# BÁO CÁO DỰ ÁN: WANNACRY DETECTOR LITE

**Sinh viên thực hiện:** Trần Huy Hoàng  
**Mã số sinh viên:** B23DCAT115  
**Học phần:** Mật mã học cơ sở (MMHCS)  
**Đơn vị:** Học viện Công nghệ Bưu chính Viễn thông (PTIT)

---

## 1. Giới thiệu dự án

### 1.1. Bối cảnh
WannaCry là một trong những cuộc tấn công ransomware quy mô lớn nhất lịch sử, lợi dụng lỗ hổng EternalBlue để lây lan và mã hóa dữ liệu trên hàng trăm nghìn máy tính toàn cầu. Việc phát hiện WannaCry đòi hỏi sự kết hợp giữa phân tích tĩnh và các kỹ thuật học máy hiện đại.

### 1.2. Mục tiêu
Xây dựng một công cụ phát hiện mã độc WannaCry nhẹ (Lite), hiệu quả, tích hợp nhiều lớp bảo vệ để tối ưu hóa khả năng phát hiện và giảm thiểu tỷ lệ cảnh báo giả (False Positive).

---

## 2. Kiến trúc hệ thống

Dự án sử dụng kiến trúc **3 Lớp phát hiện (3-Layer Detection)** kết hợp để đưa ra kết luận cuối cùng:

| Lớp | Công nghệ | Mục đích |
| :--- | :--- | :--- |
| **ML Engine** | Scikit-learn (Random Forest) | Phân tích 16 đặc trưng PE/Entropy/Byte-distribution để nhận diện hành vi bất thường. |
| **PE Analyzer** | Pefile | Kiểm tra cấu trúc tệp PE, phát hiện packer, suspicious imports và các thuộc tính bất thường. |
| **YARA Engine** | Yara-python | Sử dụng các tập luật (Rules) đặc hiệu của WannaCry (Killswitch, Mutex, Strings). |

---

## 3. Chi tiết triển khai

### 3.1. Trích xuất đặc trưng (Feature Extraction)
Hệ thống trích xuất 16 đặc trưng quan trọng từ tệp thực thi (PE), bao gồm:
- **Entropy:** Toàn bộ tệp, phân đoạn `.text`, `.data`.
- **Byte Distribution:** Biểu đồ tần suất byte (Chi-square test).
- **PE Structure:** Kích thước tệp, số lượng phân đoạn, tỷ lệ thực thi.
- **Suspicious Imports:** Các API thường bị ransomware lạm dụng (CryptoAPI, Network, Process Injection).

### 3.2. Mô hình Học máy (Machine Learning)
- **Thuật toán:** Random Forest Classifier với 200 cây quyết định.
- **Xử lý dữ liệu:** Sử dụng kỹ thuật **SMOTE** (Synthetic Minority Over-sampling Technique) để xử lý dữ liệu mất cân bằng giữa mẫu mã độc và mẫu sạch.
- **Đánh giá:** Mô hình đạt độ chính xác cao trên tập dữ liệu thử nghiệm, tập trung vào việc giảm thiểu sai số loại 2 (bỏ sót mã độc).

### 3.3. Phân tích tĩnh và YARA
- **Luật YARA:** Tập trung vào các dấu hiệu đặc trưng của WannaCry như domain killswitch (`iuqerfsodp9ifjaposdfjhgosurijfaewrwergwea.com`) và các chuỗi mutex duy nhất.
- **PE Analysis:** Cảnh báo các tệp có entropy quá cao (dấu hiệu bị nén/mã hóa) hoặc thiếu các thông tin chữ ký số hợp lệ.

---

## 4. Công nghệ sử dụng

- **Ngôn ngữ:** Python 3.10+
- **Thư viện chính:**
    - `scikit-learn`: Huấn luyện mô hình ML.
    - `pefile`: Phân tích cấu trúc tệp Windows PE.
    - `yara-python`: Thực thi các luật nhận diện mã độc.
    - `CustomTkinter`: Xây dựng giao diện người dùng (GUI) hiện đại.
    - `Pytest`: Đảm bảo chất lượng mã nguồn (Coverage > 85%).

---

## 5. Kết quả đạt được

1. **Hệ thống quét đa tầng:** Kết hợp giữa ML và Signature-based giúp phát hiện được cả các biến thể mới và các mẫu đã biết.
2. **Giao diện trực quan:** Hỗ trợ người dùng dễ dàng thực hiện quét, xem báo cáo chi tiết (JSON/CSV/PDF) và huấn luyện lại mô hình.
3. **Hiệu năng cao:** Tốc độ quét nhanh, sử dụng đa luồng (multiprocessing) để xử lý lượng lớn dữ liệu.

---

## 6. Kết luận

Dự án **WannaCry Detector Lite** không chỉ là một công cụ thực thi mà còn là một nền tảng nghiên cứu về cách kết hợp các kỹ thuật an toàn thông tin truyền thống và hiện đại. Kết quả dự án chứng minh tính khả thi của việc sử dụng Machine Learning trong việc hỗ trợ các hệ thống phòng thủ mã độc.

---
**Người báo cáo**  
*(Ký tên)*  
**Trần Huy Hoàng**
