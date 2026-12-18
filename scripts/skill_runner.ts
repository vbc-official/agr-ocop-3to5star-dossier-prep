import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
