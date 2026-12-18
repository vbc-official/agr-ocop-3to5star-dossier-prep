# Lập hồ sơ sản phẩm tham gia đánh giá phân hạng OCOP 3 đến 5 sao

> **Nhóm chuyên môn:** Nông nghiệp, OCOP, HTX & ESG Xanh | **Kho độc lập:** `vbc-official/agr-ocop-3to5star-dossier-prep` | **Giấy phép:** MIT

Hướng dẫn chuẩn bị trọn bộ hồ sơ, hoàn thiện câu chuyện sản phẩm, bao bì nhãn mác, giấy tờ an toàn thực phẩm và tự chấm điểm theo Bộ tiêu chí OCOP quốc gia để dự thi phân hạng 3 sao, 4 sao và 5 sao.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Lập hồ sơ sản phẩm tham gia đánh giá phân hạng OCOP 3 đến 5 sao** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Hợp tác xã, hộ kinh doanh hoặc doanh nghiệp nông nghiệp chuẩn bị đăng ký sản phẩm tham gia đánh giá phân hạng OCOP cấp huyện, cấp tỉnh hoặc cấp Trung ương.
- Chủ thể đã đạt OCOP 3 sao muốn nâng cấp hồ sơ, tiêu chuẩn chất lượng và câu chuyện sản phẩm để dự thi nâng hạng lên 4 sao hoặc 5 sao.
- Cần rà soát điểm yếu trong bộ tiêu chí 100 điểm trước khi hội đồng thẩm định kiểm tra thực tế tại cơ sở sản xuất.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `agr-ocop-3to5star-dossier-prep` để thực hiện: Lập hồ sơ sản phẩm tham gia đánh giá phân hạng OCOP 3 đến 5 sao."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Lập hồ sơ sản phẩm tham gia đánh giá phân hạng OCOP 3 đến 5 sao."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Lập hồ sơ sản phẩm tham gia đánh giá phân hạng OCOP 3 đến 5 sao."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Quyết định 148/QĐ-TTg của Thủ tướng Chính phủ ban hành Bộ tiêu chí và quy trình đánh giá, phân hạng sản phẩm Chương trình Mỗi xã một sản phẩm (OCOP).
- Quyết định 919/QĐ-TTg phê duyệt Chương trình Mỗi xã một sản phẩm giai đoạn 2021-2025 và các văn bản hướng dẫn của Bộ Nông nghiệp và Phát triển nông thôn.
- Luật An toàn thực phẩm 2010, Nghị định 15/2018/NĐ-CP về tự công bố sản phẩm và Nghị định 43/2017/NĐ-CP (sửa đổi bởi Nghị định 111/2021/NĐ-CP) về nhãn hàng hóa.

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Thông tin chủ thể & pháp lý** | Giấy ĐKKD hoặc Giấy chứng nhận đăng ký HTX, hộ kinh doanh; báo cáo tài chính/kết quả kinh doanh 1-2 năm gần nhất. |
| **Hồ sơ chất lượng & ATTP** | Giấy chứng nhận cơ sở đủ điều kiện ATTP (hoặc cam kết), Bản tự công bố sản phẩm và Phiếu kết quả kiểm nghiệm còn hạn trong 12 tháng. |
| **Thông tin sản phẩm & nguồn nguyên liệu** | Quy trình sản xuất, tỷ lệ nguyên liệu địa phương, hợp đồng liên kết vùng nguyên liệu, giải thưởng hoặc chứng nhận VietGAP/ISO/HACCP nếu có. |
| **Mẫu bao bì, nhãn mác & câu chuyện** | Thiết kế bao bì thực tế, mã số mã vạch/QR truy xuất, hình ảnh nhà xưởng và bản nháp câu chuyện sản phẩm gắn với văn hóa địa phương. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Thông tin chủ thể & pháp lý": "<Giấy ĐKKD hoặc Giấy chứng nhận đăng ký HTX, hộ k>",
  "Hồ sơ chất lượng & ATTP": "<Giấy chứng nhận cơ sở đủ điều kiện ATTP (hoặc ca>",
  "Thông tin sản phẩm & nguồn nguyên liệu": "<Quy trình sản xuất, tỷ lệ nguyên liệu địa phương>",
  "Mẫu bao bì, nhãn mác & câu chuyện": "<Thiết kế bao bì thực tế, mã số mã vạch/QR truy x>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Đối chiếu điều kiện tiên quyết và nhóm ngành hàng OCOP
  - Xác định sản phẩm thuộc nhóm nào trong 6 nhóm ngành hàng OCOP (Thực phẩm, Đồ uống, Thảo dược, Vải và may mặc, Lưu niệm - nội thất - trang trí, Dịch vụ du lịch cộng đồng).
  - Kiểm tra các điều kiện bắt buộc không được thiếu: nguồn gốc nguyên liệu địa phương, giấy phép ATTP/tự công bố, phiếu kiểm nghiệm chỉ tiêu an toàn và không vi phạm sở hữu trí tuệ.

### Bước 2: Tự chấm điểm theo thang 100 điểm của Quyết định 148/QĐ-TTg
  - Chấm chi tiết 3 phần: Phần A - Sản phẩm và sức mạnh cộng đồng (35 điểm), Phần B - Khả năng tiếp thị (25 điểm), Phần C - Chất lượng sản phẩm (40 điểm).
  - Xác định các tiêu chí đang bị mất điểm (như thiếu chứng nhận quản lý chất lượng tiên tiến HACCP/ISO 22000 cho mức 4-5 sao, hoặc tỷ lệ lao động địa phương chưa đạt ngưỡng).

### Bước 3: Hoàn thiện Câu chuyện sản phẩm và Bộ nhận diện bao bì
  - Viết câu chuyện sản phẩm ngắn gọn, có dẫn chứng lịch sử, thổ nhưỡng, bí quyết chế biến bản địa và tác động sinh kế cho cộng đồng nông dân.
  - Rà soát nhãn hàng hóa theo Nghị định 43/2017/NĐ-CP và 111/2021/NĐ-CP, bổ sung mã vạch GS1, mã QR truy xuất và thiết kế bao bì thân thiện môi trường.

### Bước 4: Chuẩn hóa hồ sơ môi trường, sở hữu trí tuệ và tài chính
  - Kiểm tra hồ sơ bảo vệ môi trường (giấy xác nhận kế hoạch bảo vệ môi trường hoặc đăng ký môi trường theo Luật Bảo vệ môi trường 2020).
  - Nộp đơn đăng ký nhãn hiệu tại Cục Sở hữu trí tuệ (có giấy tiếp nhận đơn hợp lệ cho 3 sao và văn bằng bảo hộ cho 4-5 sao) và hoàn thiện sổ sách kế toán cơ bản.

### Bước 5: Đóng gói bộ hồ sơ dự thi và diễn tập thẩm định thực tế
  - Sắp xếp bộ hồ sơ bản cứng và bản số hóa trên phần mềm quản lý OCOP theo đúng danh mục quy định (Phiếu đăng ký, Phương án kinh doanh, minh chứng từng tiêu chí).
  - Kiểm tra hiện trường xưởng sản xuất, khu vực đóng gói, kho bảo quản và chuẩn bị mẫu sản phẩm trưng bày cho đoàn chấm điểm.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Thang phân hạng Quyết định 148/QĐ-TTg: 90 - 100 điểm đạt 5 sao (cấp Quốc gia); 70 - dưới 90 điểm đạt 4 sao (cấp Tỉnh); 50 - dưới 70 điểm đạt 3 sao (cấp Huyện).
- Mức 4 sao và 5 sao yêu cầu bắt buộc có chứng nhận hệ thống quản lý chất lượng tiên tiến (VietGAP, GlobalG.A.P, ISO 22000, HACCP hoặc tương đương) và văn bằng bảo hộ nhãn hiệu.
- Phiếu kiểm nghiệm các chỉ tiêu an toàn thực phẩm (kim loại nặng, vi sinh, dư lượng thuốc BVTV/kháng sinh) phải do phòng thử nghiệm được công nhận ISO/IEC 17025 cấp và còn hiệu lực.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Bao bì thiếu thông tin bắt buộc như ngày sản xuất, hạn sử dụng, hướng dẫn bảo quản hoặc ghi công dụng mang tính chữa bệnh gây hiểu nhầm cho thực phẩm.
- [!] Câu chuyện sản phẩm viết chung chung, sao chép mẫu trên mạng, không chứng minh được nguồn gốc nguyên liệu tại địa phương.
- [!] Để hết hạn giấy chứng nhận ATTP hoặc dùng phiếu kiểm nghiệm quá 12 tháng khiến hồ sơ bị loại ngay ở vòng sơ tuyển.

### Checklist đầu ra bắt buộc
- [ ] Bảng tự chấm điểm chi tiết theo Quyết định 148/QĐ-TTg kèm lộ trình bù đắp tiêu chí thiếu
- [ ] Bản hoàn chỉnh Câu chuyện sản phẩm (Product Story) và Phương án sản xuất kinh doanh
- [ ] Bộ kiểm tra tuân thủ nhãn hàng hóa, bao bì, mã QR và sở hữu trí tuệ
- [ ] Danh mục hồ sơ minh chứng đầy đủ sẵn sàng nộp Hội đồng đánh giá OCOP

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/agr-ocop-3to5star-dossier-prep.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\agr-ocop-3to5star-dossier-prep` (Windows) hoặc `~/.gemini/config/plugins/agr-ocop-3to5star-dossier-prep` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/agr-ocop-3to5star-dossier-prep/` vào `.agents/skills/agr-ocop-3to5star-dossier-prep` hoặc `.claude/skills/agr-ocop-3to5star-dossier-prep`.

### Cấu trúc tệp trong Repository
```text
agr-ocop-3to5star-dossier-prep/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/agr-ocop-3to5star-dossier-prep/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
├── templates/mau-van-ban-a4-nd30.html  # Mẫu in A4 chuẩn NĐ 30/2020/NĐ-CP
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
