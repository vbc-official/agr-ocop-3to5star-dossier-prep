#!/usr/bin/env python3
"""Python runner and input validator for agr-ocop-3to5star-dossier-prep."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "376",
  "slug": "agr-ocop-3to5star-dossier-prep",
  "title": "Lập hồ sơ sản phẩm tham gia đánh giá phân hạng OCOP 3 đến 5 sao",
  "description": "Hướng dẫn chuẩn bị trọn bộ hồ sơ, hoàn thiện câu chuyện sản phẩm, bao bì nhãn mác, giấy tờ an toàn thực phẩm và tự chấm điểm theo Bộ tiêu chí OCOP quốc gia để dự thi phân hạng 3 sao, 4 sao và 5 sao.",
  "category": "Nông nghiệp, OCOP, HTX & ESG Xanh",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Thông tin chủ thể & pháp lý",
      "detail": "Giấy ĐKKD hoặc Giấy chứng nhận đăng ký HTX, hộ kinh doanh; báo cáo tài chính/kết quả kinh doanh 1-2 năm gần nhất."
    },
    {
      "field": "Hồ sơ chất lượng & ATTP",
      "detail": "Giấy chứng nhận cơ sở đủ điều kiện ATTP (hoặc cam kết), Bản tự công bố sản phẩm và Phiếu kết quả kiểm nghiệm còn hạn trong 12 tháng."
    },
    {
      "field": "Thông tin sản phẩm & nguồn nguyên liệu",
      "detail": "Quy trình sản xuất, tỷ lệ nguyên liệu địa phương, hợp đồng liên kết vùng nguyên liệu, giải thưởng hoặc chứng nhận VietGAP/ISO/HACCP nếu có."
    },
    {
      "field": "Mẫu bao bì, nhãn mác & câu chuyện",
      "detail": "Thiết kế bao bì thực tế, mã số mã vạch/QR truy xuất, hình ảnh nhà xưởng và bản nháp câu chuyện sản phẩm gắn với văn hóa địa phương."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Đối chiếu điều kiện tiên quyết và nhóm ngành hàng OCOP",
      "actions": [
        "Xác định sản phẩm thuộc nhóm nào trong 6 nhóm ngành hàng OCOP (Thực phẩm, Đồ uống, Thảo dược, Vải và may mặc, Lưu niệm - nội thất - trang trí, Dịch vụ du lịch cộng đồng).",
        "Kiểm tra các điều kiện bắt buộc không được thiếu: nguồn gốc nguyên liệu địa phương, giấy phép ATTP/tự công bố, phiếu kiểm nghiệm chỉ tiêu an toàn và không vi phạm sở hữu trí tuệ."
      ]
    },
    {
      "stepTitle": "Tự chấm điểm theo thang 100 điểm của Quyết định 148/QĐ-TTg",
      "actions": [
        "Chấm chi tiết 3 phần: Phần A - Sản phẩm và sức mạnh cộng đồng (35 điểm), Phần B - Khả năng tiếp thị (25 điểm), Phần C - Chất lượng sản phẩm (40 điểm).",
        "Xác định các tiêu chí đang bị mất điểm (như thiếu chứng nhận quản lý chất lượng tiên tiến HACCP/ISO 22000 cho mức 4-5 sao, hoặc tỷ lệ lao động địa phương chưa đạt ngưỡng)."
      ]
    },
    {
      "stepTitle": "Hoàn thiện Câu chuyện sản phẩm và Bộ nhận diện bao bì",
      "actions": [
        "Viết câu chuyện sản phẩm ngắn gọn, có dẫn chứng lịch sử, thổ nhưỡng, bí quyết chế biến bản địa và tác động sinh kế cho cộng đồng nông dân.",
        "Rà soát nhãn hàng hóa theo Nghị định 43/2017/NĐ-CP và 111/2021/NĐ-CP, bổ sung mã vạch GS1, mã QR truy xuất và thiết kế bao bì thân thiện môi trường."
      ]
    },
    {
      "stepTitle": "Chuẩn hóa hồ sơ môi trường, sở hữu trí tuệ và tài chính",
      "actions": [
        "Kiểm tra hồ sơ bảo vệ môi trường (giấy xác nhận kế hoạch bảo vệ môi trường hoặc đăng ký môi trường theo Luật Bảo vệ môi trường 2020).",
        "Nộp đơn đăng ký nhãn hiệu tại Cục Sở hữu trí tuệ (có giấy tiếp nhận đơn hợp lệ cho 3 sao và văn bằng bảo hộ cho 4-5 sao) và hoàn thiện sổ sách kế toán cơ bản."
      ]
    },
    {
      "stepTitle": "Đóng gói bộ hồ sơ dự thi và diễn tập thẩm định thực tế",
      "actions": [
        "Sắp xếp bộ hồ sơ bản cứng và bản số hóa trên phần mềm quản lý OCOP theo đúng danh mục quy định (Phiếu đăng ký, Phương án kinh doanh, minh chứng từng tiêu chí).",
        "Kiểm tra hiện trường xưởng sản xuất, khu vực đóng gói, kho bảo quản và chuẩn bị mẫu sản phẩm trưng bày cho đoàn chấm điểm."
      ]
    }
  ],
  "rules": [
    "Thang phân hạng Quyết định 148/QĐ-TTg: 90 - 100 điểm đạt 5 sao (cấp Quốc gia); 70 - dưới 90 điểm đạt 4 sao (cấp Tỉnh); 50 - dưới 70 điểm đạt 3 sao (cấp Huyện).",
    "Mức 4 sao và 5 sao yêu cầu bắt buộc có chứng nhận hệ thống quản lý chất lượng tiên tiến (VietGAP, GlobalG.A.P, ISO 22000, HACCP hoặc tương đương) và văn bằng bảo hộ nhãn hiệu.",
    "Phiếu kiểm nghiệm các chỉ tiêu an toàn thực phẩm (kim loại nặng, vi sinh, dư lượng thuốc BVTV/kháng sinh) phải do phòng thử nghiệm được công nhận ISO/IEC 17025 cấp và còn hiệu lực."
  ],
  "pitfalls": [
    "Bao bì thiếu thông tin bắt buộc như ngày sản xuất, hạn sử dụng, hướng dẫn bảo quản hoặc ghi công dụng mang tính chữa bệnh gây hiểu nhầm cho thực phẩm.",
    "Câu chuyện sản phẩm viết chung chung, sao chép mẫu trên mạng, không chứng minh được nguồn gốc nguyên liệu tại địa phương.",
    "Để hết hạn giấy chứng nhận ATTP hoặc dùng phiếu kiểm nghiệm quá 12 tháng khiến hồ sơ bị loại ngay ở vòng sơ tuyển."
  ],
  "checklist": [
    "Bảng tự chấm điểm chi tiết theo Quyết định 148/QĐ-TTg kèm lộ trình bù đắp tiêu chí thiếu",
    "Bản hoàn chỉnh Câu chuyện sản phẩm (Product Story) và Phương án sản xuất kinh doanh",
    "Bộ kiểm tra tuân thủ nhãn hàng hóa, bao bì, mã QR và sở hữu trí tuệ",
    "Danh mục hồ sơ minh chứng đầy đủ sẵn sàng nộp Hội đồng đánh giá OCOP"
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
