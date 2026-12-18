<#
.SYNOPSIS
PowerShell runner for standalone skill repository agr-ocop-3to5star-dossier-prep.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/agr-ocop-3to5star-dossier-prep'
)

$ErrorActionPreference = 'Stop'
$SkillId = '376'
$SkillSlug = 'agr-ocop-3to5star-dossier-prep'
$RepoUrl = 'https://github.com/vbc-official/agr-ocop-3to5star-dossier-prep.git'

$RequiredInputs = @(
    @{ Field = 'Thông tin chủ thể & pháp lý'; Detail = 'Giấy ĐKKD hoặc Giấy chứng nhận đăng ký HTX, hộ kinh doanh; báo cáo tài chính/kết quả kinh doanh 1-2 năm gần nhất.' },
    @{ Field = 'Hồ sơ chất lượng & ATTP'; Detail = 'Giấy chứng nhận cơ sở đủ điều kiện ATTP (hoặc cam kết), Bản tự công bố sản phẩm và Phiếu kết quả kiểm nghiệm còn hạn trong 12 tháng.' },
    @{ Field = 'Thông tin sản phẩm & nguồn nguyên liệu'; Detail = 'Quy trình sản xuất, tỷ lệ nguyên liệu địa phương, hợp đồng liên kết vùng nguyên liệu, giải thưởng hoặc chứng nhận VietGAP/ISO/HACCP nếu có.' },
    @{ Field = 'Mẫu bao bì, nhãn mác & câu chuyện'; Detail = 'Thiết kế bao bì thực tế, mã số mã vạch/QR truy xuất, hình ảnh nhà xưởng và bản nháp câu chuyện sản phẩm gắn với văn hóa địa phương.' }
)
$Checklist = @(
    'Bảng tự chấm điểm chi tiết theo Quyết định 148/QĐ-TTg kèm lộ trình bù đắp tiêu chí thiếu',
    'Bản hoàn chỉnh Câu chuyện sản phẩm (Product Story) và Phương án sản xuất kinh doanh',
    'Bộ kiểm tra tuân thủ nhãn hàng hóa, bao bì, mã QR và sở hữu trí tuệ',
    'Danh mục hồ sơ minh chứng đầy đủ sẵn sàng nộp Hội đồng đánh giá OCOP'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Lập hồ sơ sản phẩm tham gia đánh giá phân hạng OCOP 3 đến 5 sao'
            Category = 'Nông nghiệp, OCOP, HTX & ESG Xanh'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
