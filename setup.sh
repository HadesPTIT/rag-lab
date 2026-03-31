#!/usr/bin/env bash
# Script tự động cài đặt và cấu hình RAG Lab cho macOS

# Báo lỗi và dừng script ngay lập tức nếu văng ra lỗi ở bất kỳ lệnh nào
set -e

echo "Bắt đầu tự động dựng môi trường RAG Lab..."
echo "------------------------------------------------"

# Bước 1 & 2: Tạo và kích hoạt Virtual Environment
echo "1. Đang tạo môi trường ảo Python (venv)..."
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo "[OK] Tạo venv thành công."
else
    echo "[OK] Môi trường ảo venv đã tồn tại, tự động bỏ qua khởi tạo."
fi

echo "2. Đang kích hoạt môi trường ảo..."
source venv/bin/activate

# Bước 3: Cài đặt thư viện
echo "3. Đang cài đặt thư viện từ requirements.txt..."
pip install --upgrade pip
pip install -r requirements.txt

# Bước 4: Thiết lập file .env (Để điền API Key)
echo "4. Thiết lập file .env chứa Configuration..."
NEED_API_KEY=0
if [ ! -f .env ]; then
    cp .env.example .env
    echo "[WARNING] Đã tạo file .env từ mẫu có sẵn. Chưa có API Key."
    echo "          -> VUI LÒNG MỞ FILE .env VÀ ĐIỀN GEMINI_API_KEY CỦA BẠN VÀO."
    NEED_API_KEY=1
else
    echo "[OK] File .env đã tồn tại."
fi

# Bước 5: Đảm bảo có mục docs/
echo "5. Đảm bảo dữ liệu đầu vào..."
if [ ! -d "docs" ]; then
    mkdir docs
    # Tạo 1 file txt vui vẻ hướng dẫn thay thế vì ko ép dùng sample.txt nữa
    echo "Thư mục này dùng để chứa tài liệu. Bạn hãy thả các file đuôi .txt vào đây để tiến hành tìm kiếm (Ví dụ: quy_dinh_cong_ty.txt)" > docs/huong_dan_su_dung.txt
    echo "[OK] Đã tạo thư mục docs/ và file hướng dẫn."
else
    echo "[OK] Thư mục docs/ đã sẵn sàng nạp file."
fi

echo "------------------------------------------------"

if [ "$NEED_API_KEY" -eq 1 ]; then
    echo "HOÀN TẤT CÀI ĐẶT CƠ BẢN!"
    echo "Hệ thống tạm dừng tại đây vì bạn cần cấu hình API Key để có thể kết nối Gemini."
    echo "HƯỚNG DẪN THỰC THI:"
    echo "1. Mở file .env để dán GEMINI_API_KEY của Google vào."
    echo "2. Sau khi lưu file .env, hãy chạy lại lệnh: ./setup.sh"
else
    echo "Mọi cấu hình đã hoàn tất. Đang tự động khởi chạy ứng dụng..."
    echo "================================================"
    python3 main.py
fi
