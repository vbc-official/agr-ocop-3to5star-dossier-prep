#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="376"
SKILL_SLUG="agr-ocop-3to5star-dossier-prep"
REPO_URL="https://github.com/vbc-official/agr-ocop-3to5star-dossier-prep.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Thông tin chủ thể & pháp lý" "Giấy ĐKKD hoặc Giấy chứng nhận đăng ký HTX, hộ kinh doanh; báo cáo tài chính/kết quả kinh doanh 1-2 năm gần nhất."
  printf '  - %s: %s\n' "Hồ sơ chất lượng & ATTP" "Giấy chứng nhận cơ sở đủ điều kiện ATTP (hoặc cam kết), Bản tự công bố sản phẩm và Phiếu kết quả kiểm nghiệm còn hạn trong 12 tháng."
  printf '  - %s: %s\n' "Thông tin sản phẩm & nguồn nguyên liệu" "Quy trình sản xuất, tỷ lệ nguyên liệu địa phương, hợp đồng liên kết vùng nguyên liệu, giải thưởng hoặc chứng nhận VietGAP/ISO/HACCP nếu có."
  printf '  - %s: %s\n' "Mẫu bao bì, nhãn mác & câu chuyện" "Thiết kế bao bì thực tế, mã số mã vạch/QR truy xuất, hình ảnh nhà xưởng và bản nháp câu chuyện sản phẩm gắn với văn hóa địa phương."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bảng tự chấm điểm chi tiết theo Quyết định 148/QĐ-TTg kèm lộ trình bù đắp tiêu chí thiếu"
  printf '%s\n' "2. [ ] Bản hoàn chỉnh Câu chuyện sản phẩm (Product Story) và Phương án sản xuất kinh doanh"
  printf '%s\n' "3. [ ] Bộ kiểm tra tuân thủ nhãn hàng hóa, bao bì, mã QR và sở hữu trí tuệ"
  printf '%s\n' "4. [ ] Danh mục hồ sơ minh chứng đầy đủ sẵn sàng nộp Hội đồng đánh giá OCOP"
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
