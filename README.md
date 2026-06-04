# 🤖 Chatbot ABC Trading - Hệ thống hỗ trợ kinh doanh AI

## 📋 Mô tả
Chatbot AI được xây dựng để hỗ trợ Công ty ABC Trading (doanh nghiệp thương mại - bán hàng online) với các chức năng:
- 💬 Tư vấn sản phẩm 24/7
- 📦 Xử lý đơn hàng trực tuyến
- ❓ Trả lời câu hỏi thường gặp
- 👥 Quản lý dữ liệu khách hàng

## 🎯 Tính năng chính

### 1. Tư vấn sản phẩm
- Tìm kiếm sản phẩm theo tên, danh mục
- Hiển thị thông tin giá, mô tả, số lượng tồn kho
- Gợi ý sản phẩm phù hợp

### 2. Xử lý đơn hàng
- Tiếp nhận thông tin khách hàng (tên, SĐT)
- Xác nhận sản phẩm, số lượng
- Tạo mã đơn hàng tự động
- Cập nhật tồn kho

### 3. Hỗ trợ khách hàng
- Trả lời FAQ về: giao hàng, thanh toán, bảo hành
- Tư vấn kích cỡ, màu sắc
- Hỗ trợ 24/7

### 4. Quản lý dữ liệu
- Lưu thông tin khách hàng
- Theo dõi lịch sử mua hàng
- Tính toán giá trị khách hàng (lifetime value)

## 🚀 Cách sử dụng

### Yêu cầu
- Python 3.7+
- Không cần thư viện ngoài

### Chạy chatbot
```bash
python chatbot.py
```

### Ví dụ tương tác
```
👤 Bạn: Xin chào
🤖 Bot: Xin chào! 👋 Tôi là chatbot ABC Trading...

👤 Bạn: Bạn có áo sơ mi không?
🤖 Bot: 📦 Áo sơ mi nam
   Giá: 199,000đ
   Mô tả: Áo sơ mi nam 100% cotton, nhiều màu sắc
   Còn lại: 150 sản phẩm

👤 Bạn: Tôi muốn đặt hàng
🤖 Bot: 📝 Để đặt hàng, vui lòng cung cấp...
```

## 📁 Cấu trúc tệp
```
chatbot-abc-trading/
├── chatbot.py           # Mã nguồn chatbot
├── README.md            # Hướng dẫn sử dụng
└── KE_HOACH_CHATBOT_ABC_TRADING.docx  # Bản kế hoạch chi tiết
```

## 🛠️ Công nghệ
- **Ngôn ngữ**: Python 3
- **Xử lý ngôn ngữ tự nhiên (NLP)**: Regex, pattern matching
- **Cơ sở dữ liệu**: Dictionary (tính năng lưu trữ dữ liệu)

## 📊 Dữ liệu mẫu

### Sản phẩm
- Áo sơ mi nam: 199,000đ
- Quần jean nam: 299,000đ
- Giày thể thao: 899,000đ
- Túi xách nữ: 499,000đ
- Mũ lưỡi trai: 149,000đ

## 🔮 Mở rộng tương lai
- Tích hợp Machine Learning để cải thiện hiểu biết
- Kết nối với API website bán hàng
- Hỗ trợ đa ngôn ngữ
- Tích hợp thanh toán trực tuyến
- Phân tích sentiment khách hàng

## 📝 Tác giả
Bài tập thực hành - Khoa Công nghệ thông tin
Định hướng khởi nghiệp - Tin 2 CN

---
**Phiên bản**: 1.0  
**Ngày tạo**: 2026-06-04
