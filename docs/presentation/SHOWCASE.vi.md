<p align="center"><img src="images/banner-vi.png" alt="HiTechCloud cho Continue"></p>

# Showcase: HiTechCloud cho Continue

[English](SHOWCASE.md) · **Tiếng Việt** · [Về README](../../README.vi.md)

Các block Continue cho tài khoản HiTechCloud và mô hình AI Gateway.

Tải về: [PowerPoint](hitechcloud-continue-vi.pptx) · [PDF](hitechcloud-continue-vi.pdf)

## Chép block thay vì tự viết YAML

| Trước đây | Với dự án này |
| --- | --- |
| Tự viết từng block MCP và mô hình theo tài liệu | Block làm sẵn vào .continue/ bằng một lệnh |
| Khoá nằm trong tệp cấu hình | Block chỉ tham chiếu secret trong ~/.continue/.env |
| Mỗi trình soạn thảo cấu hình một kiểu | Cùng bộ tệp dùng cho VS Code, JetBrains và cn |

## Các block có sẵn

<img src="images/features-vi.png" alt="MCP tài khoản; Mô hình Gateway; MCP mô hình; Quy tắc; 52 skill; Ví dụ đầy đủ">

## Các phần nối với nhau thế nào

<img src="images/flow-vi.png" alt="Secret → Block → Chế độ Agent → Bạn duyệt">

## Trong repo có gì

| Thành phần | Nhiệm vụ |
| --- | --- |
| .continue/ | Máy chủ MCP, mô hình, quy tắc và skill theo bố cục Continue |
| blocks/ | Bản dùng OAuth và MCP mô hình của AI Gateway |
| examples/ | config.yaml và .env.example |
| scripts/install.py | Cài toàn cục hoặc theo dự án, và gỡ cài đặt |

## Các bước thiết lập

1. Tạo token chỉ có quyền cần dùng
2. Đặt token vào ~/.continue/.env
3. Chạy install.py global
4. Mở chế độ Agent và hỏi về dịch vụ của bạn

```bash
git clone --depth 1 \
  https://github.com/hitechcloudvn/hitechcloud-continue.git
cd hitechcloud-continue

# secrets live in ~/.continue/.env
#   HITECHCLOUD_TOKEN=hbuat_...
#   HITECHCLOUD_AI_API_KEY=sk-...

python3 scripts/install.py global
python3 scripts/install.py project /path/to/project
```

## Điều cần biết

- **Nên dùng token.** OAuth của Continue có thể bị máy chủ kiểm chặt từ chối; khi đó dùng block token
- **Chưa có trên Continue Hub.** Block đúng định dạng Hub, chờ HiTechCloud đăng
- **Gọi mô hình có tính phí.** Lượt gọi AI Gateway trừ vào ví AI Hub của bạn

## Xem trước bài giới thiệu

[<img src="images/deck-vi.png" alt="Xem trước bài giới thiệu">](hitechcloud-continue-vi.pdf)
