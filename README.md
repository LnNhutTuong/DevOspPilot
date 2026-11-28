# DevOpsPilot

Trợ lý AI hỗ trợ phân tích sự cố hạ tầng, Docker và Linux, được xây dựng bằng **Google Agent Development Kit (ADK)**.

> **Trạng thái hiện tại:** Phiên bản nền tảng (hỏi-đáp & tư vấn). Agent hiện phân tích vấn đề dựa trên thông tin người dùng cung cấp, gợi ý các bước xử lý an toàn và giải thích lệnh trước khi khuyên dùng (chưa tích hợp tool thực thi trực tiếp).

---

## Tính năng hiện tại

- Giải thích các vấn đề liên quan đến **Docker** và **Linux**.
- Phân tích lỗi hạ tầng từ mô tả hoặc log do người dùng gửi.
- Đề xuất các bước kiểm tra, khắc phục an toàn và giải thích rõ tác dụng của từng câu lệnh.
- Tuân thủ nguyên tắc không bịa đặt thông tin hệ thống và luôn tách biệt giữa **bằng chứng** với **suy đoán**.

---

## Cấu trúc thư mục

```text
devopspilot/
├── devops_agent/
│   ├── __init__.py    # Khai báo root_agent (DevOpsPilot)
│   ├── agent.py       # (Chờ mở rộng / tách cấu hình agent)
│   └── .env           # Chứa GOOGLE_API_KEY (không commit lên Git)
├── .gitignore
└── README.md
```

---

## Yêu cầu hệ thống

- **Python**: `3.12+`
- **uv** (khuyến nghị để quản lý môi trường ảo và package)
- **Google AI Studio API Key** (`GOOGLE_API_KEY`)

---

## Cài đặt & Chạy thử

1. **Clone repository:**

   ```bash
   git clone https://github.com/<github-username>/devopspilot.git
   cd devopspilot
   ```

2. **Tạo môi trường ảo và cài đặt thư viện:**

   ```bash
   uv venv --seed
   source .venv/bin/activate
   uv pip install google-adk python-dotenv
   ```

3. **Cấu hình biến môi trường:**

   Tạo hoặc cập nhật file `devops_agent/.env`:

   ```env
   GOOGLE_API_KEY=your_google_ai_studio_api_key
   ```

4. **Khởi chạy giao diện Web UI của ADK:**

   ```bash
   adk web
   ```

   *(Hoặc chạy trực tiếp không cần activate: `./.venv/bin/adk web`)*

   Sau đó mở trình duyệt tại `http://127.0.0.1:8000` và chọn app **`devops_agent`**.

---

## Roadmap (Luồng xử lý & Tính năng dự kiến)

Mục tiêu tiếp theo của **DevOpsPilot** là tự động hóa quy trình chẩn đoán sự cố container theo 6 bước:

1. **Tiếp nhận yêu cầu**: Phân tích câu hỏi và xác định container cần kiểm tra.
2. **Thu thập dữ liệu**: Gọi Docker tools để lấy trạng thái container, logs và thông tin cấu hình được phép truy cập.
3. **Phân tích**: Sử dụng Gemini để phân tích logs, đối chiếu các dấu hiệu như lỗi kết nối DB, thiếu biến môi trường, OOM (Out of Memory) hoặc lỗi ứng dụng.
4. **Đưa ra chẩn đoán**: Nêu rõ nguyên nhân có khả năng xảy ra, bằng chứng đi kèm và mức độ chắc chắn.
5. **Đề xuất xử lý**: Đưa ra các lệnh khắc phục, giải thích tác dụng và rủi ro trước khi thực hiện.
6. **Báo cáo**: Lưu lại lịch sử chẩn đoán và kết quả kiểm thử.

---

## Tác giả & Giấy phép

- **Tác giả:** [@<github-username>](https://github.com/<github-username>)
- **License:** `<LICENSE>` *(ví dụ: MIT — cập nhật sau)*
