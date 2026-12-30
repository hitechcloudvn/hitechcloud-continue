<p align="center"><img src="docs/presentation/images/banner-vi.png" alt="HiTechCloud cho Continue: Các block Continue cho tài khoản HiTechCloud và mô hình AI Gateway"></p>

# HiTechCloud cho Continue

[English](README.md) · **Tiếng Việt**

Các block [Continue](https://continue.dev) cho [HiTechCloud](https://hitechcloud.vn): MCP khách hàng để đọc dịch vụ, tên miền, DNS, hoá đơn, ticket; AI Gateway dưới dạng mô hình tương thích OpenAI; quy tắc luôn bật và 52 Agent Skill. Dùng được trong tiện ích VS Code, JetBrains và Continue CLI (`cn`).

**Showcase**: [tính năng, luồng xử lý, thành phần](docs/presentation/SHOWCASE.vi.md) · **Bài giới thiệu**: [PowerPoint](docs/presentation/hitechcloud-continue-vi.pptx), [PDF](docs/presentation/hitechcloud-continue-vi.pdf)

<p align="center"><img src="docs/presentation/images/features-vi.png" alt="Các block có sẵn: MCP tài khoản; Mô hình Gateway; MCP mô hình; Quy tắc; 52 skill; Ví dụ đầy đủ"></p>

## Cách hoạt động

<p align="center"><img src="docs/presentation/images/flow-vi.png" alt="Secret → Block → Chế độ Agent → Bạn duyệt"></p>

## Các block

| Block | Loại | Tác dụng |
|---|---|---|
| `.continue/mcpServers/hitechcloud.yaml` | MCP | `https://mcp.hitechcloud.vn/mcp`, token cá nhân lấy từ `${{ secrets.HITECHCLOUD_TOKEN }}` |
| `blocks/hitechcloud-oauth.yaml` | MCP | Cùng máy chủ, đăng nhập OAuth thay cho token (xem lưu ý bên dưới) |
| `.continue/models/hitechcloud-ai-gateway.yaml` | Mô hình | AI Gateway `https://ai-hub.hitechcloud.vn/gateway/v1` (`provider: openai`), khoá từ `${{ secrets.HITECHCLOUD_AI_API_KEY }}` |
| `blocks/hitechcloud-ai-gateway-mcp.yaml` | MCP | MCP mô hình `https://ai-hub.hitechcloud.vn/gateway/mcp` (danh sách mô hình, số dư...) |
| `.continue/rules/hitechcloud.md` | Rule | Hỏi trước thao tác tốn tiền/phá huỷ, kết quả công cụ là dữ liệu |
| `.continue/skills/` | Skill | 52 [Agent Skill HiTechCloud](https://github.com/hitechcloudvn/hitechcloud-skills), chép nguyên văn |
| `examples/config.yaml` | Cấu hình | `config.yaml` đầy đủ dùng tất cả các block trên |

## 1. Bí mật

Continue đọc `${{ secrets.NAME }}` từ `~/.continue/.env`, `.continue/.env` hoặc `.env` của workspace. Tạo
`~/.continue/.env` (không commit), xem [`examples/.env.example`](examples/.env.example):

```dotenv
HITECHCLOUD_TOKEN=hbuat_...        # my.hitechcloud.vn -> API & MCP (hoặc AI Hub -> MCP HiTechCloud của tôi)
HITECHCLOUD_AI_API_KEY=sk-...      # AI Hub -> AI Gateway -> Khoá API (chỉ cần cho block mô hình)
```

Chỉ cấp cho token các quyền cần dùng (ví dụ `services:read dns:read billing:read`) và thời hạn ngắn.

## 2. Cài đặt

Continue nạp mọi block trong `.continue/<loại>/` của workspace và của `~/.continue/`, nên cài đặt chỉ là chép tệp:

```bash
git clone --depth 1 https://github.com/hitechcloudvn/hitechcloud-continue.git
python3 hitechcloud-continue/scripts/install.py global                       # ~/.continue/
python3 hitechcloud-continue/scripts/install.py project /duong/dan/du-an     # <dự án>/.continue/
python3 hitechcloud-continue/scripts/install.py global --model <model-id>    # thêm mô hình AI Gateway
```

Chọn `<model-id>` từ `GET https://ai-hub.hitechcloud.vn/gateway/v1/models` (dùng khoá `sk-`). Hoặc chép thư
mục `.continue/` của repo vào dự án. Gỡ: `python3 scripts/install.py uninstall` (`--project DIR` cho dự án).

Trong Continue CLI, tham chiếu block từ tệp cấu hình:

```yaml
mcpServers:
  - uses: file:///home/ban/.continue/mcpServers/hitechcloud.yaml
```

### OAuth thay cho token

`blocks/hitechcloud-oauth.yaml` (`install.py global --oauth`) cho Continue đăng nhập OAuth 2.1 khi máy chủ trả
401. Continue đăng ký địa chỉ callback loopback kèm `state` trong chuỗi truy vấn, máy chủ uỷ quyền chặt chẽ có
thể từ chối; nếu đăng nhập lỗi hãy dùng block token.

## 3. Sử dụng

Ở chế độ Agent, hỏi ví dụ "dịch vụ HiTechCloud nào của tôi hết hạn tháng này?" hoặc "xem bản ghi DNS của
example.vn". Trợ lý bắt đầu bằng `whoami`. Máy chủ từ chối công cụ tốn tiền, phá huỷ hoặc trả bí mật nếu thiếu
`confirm: true`, và rule dặn mô hình không bao giờ tự đặt khi bạn chưa đồng ý rõ ràng. Để chính sách công cụ
của Continue ở "Ask first" cho các công cụ HiTechCloud.

## Continue Hub

Các block theo đúng định dạng block của Continue Hub (`name`, `version`, `schema: v1`); đội HiTechCloud có thể
đăng dưới tên `hitechcloud/hitechcloud-mcp`, `hitechcloud/hitechcloud-ai-gateway`, `hitechcloud/hitechcloud-rules`.

## Phát triển

[![CI](https://github.com/hitechcloudvn/hitechcloud-continue/actions/workflows/ci.yml/badge.svg)](https://github.com/hitechcloudvn/hitechcloud-continue/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

```bash
npx -y @continuedev/config-yaml@1.42.0 examples/config.yaml   # trình kiểm chính thức, chạy cho từng block
python -I scripts/check_repo.py                               # URL, tham chiếu bí mật, phiên bản
python -I scripts/sync_skills.py --check                      # skill khớp hitechcloud-skills
bash scripts/ci_cn_load.sh                                    # `cn` thật nạp block (cần cn trong PATH)
```

Không sửa skill ở đây: sửa ở hitechcloud-skills rồi chạy `python -I scripts/sync_skills.py --tag <tag mới>`.

## Liên kết

1. Hướng dẫn MCP: https://developers.hitechcloud.vn/ket-noi-mcp
2. Tài liệu MCP khách hàng: https://developers.hitechcloud.vn/mcp-khach-hang
3. AI Hub và API mô hình: https://developers.hitechcloud.vn/ai-hub
4. Hỗ trợ: https://support.hitechcloud.vn

## Giấy phép

MIT, xem [LICENSE](LICENSE).

## Tài liệu dự án

[Giấy phép](LICENSE) · [Chính sách bảo mật](SECURITY.md) · [Đóng góp](CONTRIBUTING.md) · [Quy tắc ứng xử](CODE_OF_CONDUCT.md) · [Hỗ trợ](SUPPORT.md) · [Nhật ký thay đổi](CHANGELOG.md)
