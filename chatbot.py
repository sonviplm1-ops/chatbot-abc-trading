#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Chatbot AI hỗ trợ kinh doanh cho Công ty ABC Trading
Tính năng: Tư vấn sản phẩm, Xử lý đơn hàng, Hỗ trợ khách hàng
"""

import json
import re
from datetime import datetime
from typing import Dict, List, Tuple

class ChatbotABCTrading:
    def __init__(self):
        self.customer_data = {}
        self.orders = []
        self.products = self._init_products()
        self.faq = self._init_faq()
        self.conversation_log = []
        
    def _init_products(self) -> Dict:
        """Khởi tạo danh mục sản phẩm"""
        return {
            "sp001": {
                "name": "Áo sơ mi nam",
                "price": 199000,
                "description": "Áo sơ mi nam 100% cotton, nhiều màu sắc",
                "stock": 150,
                "category": "quần áo"
            },
            "sp002": {
                "name": "Quần jean nam",
                "price": 299000,
                "description": "Quần jean nam mẫu mới, co giãn tốt",
                "stock": 200,
                "category": "quần áo"
            },
            "sp003": {
                "name": "Giày thể thao",
                "price": 899000,
                "description": "Giày thể thao cao cấp, thoải mái và bền",
                "stock": 100,
                "category": "giày dép"
            },
            "sp004": {
                "name": "Túi xách nữ",
                "price": 499000,
                "description": "Túi xách nữ da PU chất lượng cao",
                "stock": 80,
                "category": "phụ kiện"
            },
            "sp005": {
                "name": "Mũ lưỡi trai",
                "price": 149000,
                "description": "Mũ lưỡi trai thời trang, nhiều kiểu",
                "stock": 250,
                "category": "phụ kiện"
            }
        }
    
    def _init_faq(self) -> Dict:
        """Khởi tạo câu hỏi thường gặp"""
        return {
            "giao_hang": {
                "keywords": ["giao hàng", "ship", "vận chuyển", "bao lâu", "phí ship"],
                "answer": "🚚 Chúng tôi giao hàng toàn quốc trong 2-3 ngày làm việc. "
                         "Phí vận chuyển: Miễn phí cho đơn hàng trên 500k, "
                         "dưới 500k là 20k."
            },
            "thanh_toan": {
                "keywords": ["thanh toán", "trả tiền", "chuyển khoản", "COD", "tiền mặt"],
                "answer": "💳 Chúng tôi hỗ trợ các hình thức thanh toán: "
                         "Chuyển khoản, COD (trả tiền khi nhận), Ví điện tử."
            },
            "bao_hanh": {
                "keywords": ["bảo hành", "đổi trả", "lỗi", "hư hỏng", "hoàn tiền"],
                "answer": "✅ Chính sách đổi trả: Hàng lỗi/hư hỏng được đổi trong 30 ngày. "
                         "Hàng còn nguyên seal được hoàn tiền 100% trong 7 ngày."
            },
            "size": {
                "keywords": ["size", "kích cỡ", "kích thước", "số", "XS", "M", "L", "XL"],
                "answer": "📏 Vui lòng tham khảo bảng size chi tiết trên website. "
                         "Nếu cần tư vấn, hãy cho tôi biết chiều cao và cân nặng của bạn."
            },
            "khuyen_mai": {
                "keywords": ["khuyến mãi", "sale", "giảm giá", "discount", "mã", "voucher"],
                "answer": "🎉 Hiện tại chúng tôi có các khuyến mãi: "
                         "- Giảm 10% cho khách hàng mới\n"
                         "- Mua 2 sản phẩm giảm 15%\n"
                         "- Tích điểm mua hàng, tích 100 điểm = 100k tiền mặt"
            }
        }
    
    def extract_customer_info(self, user_input: str) -> Tuple[str, str]:
        """Trích xuất tên và số điện thoại từ input"""
        phone_pattern = r'(?:0|\+84)[0-9]{9,10}'
        phone = re.search(phone_pattern, user_input)
        phone_number = phone.group(0) if phone else None
        
        # Tìm tên (giả định tên là từ đầu tiên hoặc sau từ "tên")
        name_pattern = r'(?:tên|name|gọi|là)\s+([A-Za-zÀ-ỿ\s]+)'
        name_match = re.search(name_pattern, user_input, re.IGNORECASE)
        name = name_match.group(1).strip() if name_match else "Khách hàng"
        
        return name, phone_number
    
    def search_products(self, query: str) -> List[Dict]:
        """Tìm kiếm sản phẩm theo từ khóa"""
        query = query.lower()
        results = []
        for product_id, product in self.products.items():
            if (query in product['name'].lower() or 
                query in product['description'].lower() or
                query in product['category'].lower()):
                results.append({**product, "id": product_id})
        return results
    
    def create_order(self, customer_name: str, customer_phone: str, 
                    product_id: str, quantity: int) -> Dict:
        """Tạo đơn hàng mới"""
        if product_id not in self.products:
            return {"success": False, "message": "Sản phẩm không tồn tại"}
        
        product = self.products[product_id]
        if product['stock'] < quantity:
            return {"success": False, 
                   "message": f"Hàng không đủ. Còn lại: {product['stock']} sản phẩm"}
        
        order = {
            "order_id": f"ORD{len(self.orders) + 1:05d}",
            "customer_name": customer_name,
            "customer_phone": customer_phone,
            "product_id": product_id,
            "product_name": product['name'],
            "quantity": quantity,
            "unit_price": product['price'],
            "total_price": product['price'] * quantity,
            "order_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "status": "Chờ xác nhận"
        }
        
        self.orders.append(order)
        product['stock'] -= quantity
        
        if customer_phone not in self.customer_data:
            self.customer_data[customer_phone] = {
                "name": customer_name,
                "phone": customer_phone,
                "orders_count": 0,
                "total_spent": 0,
                "registration_date": datetime.now().strftime("%Y-%m-%d")
            }
        
        self.customer_data[customer_phone]['orders_count'] += 1
        self.customer_data[customer_phone]['total_spent'] += order['total_price']
        
        return {"success": True, "order": order}
    
    def find_faq_answer(self, user_input: str) -> str:
        """Tìm câu trả lời từ FAQ"""
        user_input_lower = user_input.lower()
        for category, faq_item in self.faq.items():
            for keyword in faq_item['keywords']:
                if keyword in user_input_lower:
                    return faq_item['answer']
        return None
    
    def format_product_info(self, product_id: str) -> str:
        """Định dạng thông tin sản phẩm"""
        if product_id not in self.products:
            return "Sản phẩm không tồn tại"
        
        product = self.products[product_id]
        return (f"📦 {product['name']}\n"
               f"   Giá: {product['price']:,}đ\n"
               f"   Mô tả: {product['description']}\n"
               f"   Còn lại: {product['stock']} sản phẩm")
    
    def process_input(self, user_input: str) -> str:
        """Xử lý input từ người dùng"""
        self.conversation_log.append({"user": user_input, "timestamp": datetime.now().isoformat()})
        
        user_input_lower = user_input.lower()
        
        # 1. Chào hỏi
        if any(word in user_input_lower for word in ["hello", "hi", "xin chào", "chào", "halo"]):
            return ("Xin chào! 👋 Tôi là chatbot ABC Trading.\n"
                   "Tôi có thể giúp bạn:\n"
                   "1️⃣ Tìm kiếm sản phẩm\n"
                   "2️⃣ Đặt hàng\n"
                   "3️⃣ Trả lời các câu hỏi thường gặp\n"
                   "4️⃣ Theo dõi đơn hàng\n\n"
                   "Bạn cần tôi giúp gì?")
        
        # 2. Tìm kiếm sản phẩm
        if any(word in user_input_lower for word in ["tìm", "muốn", "có", "cần", "bao nhiêu tiền"]):
            # Trích xuất từ khóa sản phẩm
            for product_id, product in self.products.items():
                if product['name'].lower() in user_input_lower or \
                   any(cat_word in user_input_lower for cat_word in product['category'].split()):
                    return self.format_product_info(product_id)
            
            # Tìm kiếm generic
            search_results = self.search_products(user_input)
            if search_results:
                response = "🔍 Các sản phẩm phù hợp:\n\n"
                for product in search_results:
                    response += (f"• {product['name']}: {product['price']:,}đ "
                               f"({product['stock']} sản phẩm)\n")
                return response
            else:
                return "😔 Xin lỗi, chúng tôi không tìm thấy sản phẩm bạn cần. Vui lòng thử lại!"
        
        # 3. Đặt hàng
        if any(word in user_input_lower for word in ["đặt hàng", "order", "mua", "đặt mua"]):
            return ("📝 Để đặt hàng, vui lòng cung cấp:\n"
                   "1. Tên của bạn\n"
                   "2. Số điện thoại\n"
                   "3. Tên sản phẩm và số lượng\n\n"
                   "Ví dụ: 'Tôi tên Nguyễn Văn A, số điện thoại 0912345678, "
                   "muốn mua 2 cái áo sơ mi nam'")
        
        # 4. FAQ
        faq_answer = self.find_faq_answer(user_input)
        if faq_answer:
            return faq_answer
        
        # 5. Xem danh mục
        if any(word in user_input_lower for word in ["danh mục", "sản phẩm", "có gì", "bán gì"]):
            response = "📚 Danh mục sản phẩm của chúng tôi:\n\n"
            for product_id, product in self.products.items():
                response += (f"• {product['name']}: {product['price']:,}đ\n")
            return response
        
        # 6. Cảm ơn / Tạm biệt
        if any(word in user_input_lower for word in ["cảm ơn", "thank", "tạm biệt", "bye", "goodbye"]):
            return "Cảm ơn bạn đã tin tưởng ABC Trading! 😊 Hẹn gặp lại!"
        
        # 7. Mặc định
        return ("Tôi chưa hiểu rõ yêu cầu của bạn. 🤔\n"
               "Vui lòng chọn một trong các tùy chọn:\n"
               "• Tìm kiếm sản phẩm\n"
               "• Đặt hàng\n"
               "• Hỏi về chính sách giao hàng, thanh toán, bảo hành\n"
               "• Xem danh mục sản phẩm\n\n"
               "Hoặc gõ 'trợ giúp' để xem thêm!")
    
    def run(self):
        """Chạy chatbot"""
        print("=" * 60)
        print("🤖 CHATBOT ABC TRADING - Hỗ trợ kinh doanh 24/7")
        print("=" * 60)
        print("(Gõ 'quit' hoặc 'exit' để thoát)\n")
        
        while True:
            try:
                user_input = input("👤 Bạn: ").strip()
                
                if not user_input:
                    continue
                
                if user_input.lower() in ['quit', 'exit', 'thoát']:
                    print("🤖 Bot: Cảm ơn bạn đã sử dụng dịch vụ! Tạm biệt! 👋")
                    break
                
                response = self.process_input(user_input)
                print(f"🤖 Bot: {response}\n")
                
            except KeyboardInterrupt:
                print("\n🤖 Bot: Tạm biệt!")
                break
            except Exception as e:
                print(f"❌ Lỗi: {str(e)}\n")

def main():
    """Hàm chính"""
    chatbot = ChatbotABCTrading()
    
    # Demo dữ liệu
    print("\n📊 THÔNG TIN DEMO:\n")
    print("Danh sách sản phẩm:")
    for product_id, product in chatbot.products.items():
        print(f"  - {product['name']}: {product['price']:,}đ")
    
    print("\n" + "=" * 60 + "\n")
    
    # Chạy chatbot
    chatbot.run()
    
    # Hiển thị thống kê
    print("\n" + "=" * 60)
    print("📈 THỐNG KÊ CHATBOT:")
    print(f"Số lượt hội thoại: {len(chatbot.conversation_log)}")
    print(f"Số đơn hàng: {len(chatbot.orders)}")
    print(f"Số khách hàng: {len(chatbot.customer_data)}")
    print("=" * 60)

if __name__ == "__main__":
    main()
