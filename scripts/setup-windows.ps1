# ============================================================
# AI Workflow Kit - Windows 一键安装脚本
# 用法：在新 Windows 电脑的 PowerShell 里执行（见 README 说明）
# 前置：仅要求 Windows 10/11 + 网络。脚本自动装 Node/Git/Claude Code。
# 模型：直连 Magpie 中转（需与 192.168.100.8 同一局域网）
# ============================================================

$ErrorActionPreference = "Stop"
$RepoUrl = "https://gitee.com/li_jian-Lee/ai-workflow-kit.git"
$MagpieBase = "http://192.168.100.8:3000"
$MagpieToken = "sk-jqcB0gWQm5TF6pK4Oz06KNCRAUGPPRK2GIx0tw6DWKmRMAk5"
$Model = "zhipu/glm-5.3-flash"

function Write-Step($msg) { Write-Host "`n==> $msg" -ForegroundColor Cyan }
function Write-Ok($msg)   { Write-Host "    [OK] $msg" -ForegroundColor Green }

# ---------- 0. 检查 Magpie 可达 ----------
Write-Step "检查模型中转可达性 ($MagpieBase)"
try {
    $r = Invoke-RestMethod -Uri "$MagpieBase/api/status" -TimeoutSec 8
    Write-Ok "模型中转在线 (New API $($r.data.version))"
} catch {
    Write-Host "    [!] 中转不可达。请确认：这台电脑与 192.168.100.8 在同一局域网，且 Mac 上 colima/docker 在运行。" -ForegroundColor Yellow
    $cont = Read-Host "    仍要继续吗？(y=继续跳过模型配置 / n=退出)"
    if ($cont -ne "y") { exit 1 }
}

# ---------- 1. Node.js ----------
Write-Step "检查/安装 Node.js (需要 >= 18)"
$node = Get-Command node -ErrorAction SilentlyContinue
if ($node) {
    $v = (node --version) -replace 'v','' -split '\.'
    if ([int]$v[0] -ge 18) { Write-Ok "Node $(node --version) 已安装" }
    else { Write-Host "    Node 版本过低，请到 https://nodejs.org 装 LTS 版后重跑本脚本" -ForegroundColor Red; exit 1 }
} else {
    Write-Host "    未检测到 Node，尝试 winget 静默安装..." -ForegroundColor Yellow
    winget install OpenJS.NodeJS.LTS --accept-source-agreements --accept-package-agreements 2>$null
    if (-not (Get-Command node -ErrorAction SilentlyContinue)) {
        # winget 装完 PATH 未刷新，提示手动
        Write-Host "    Node 已安装但当前终端 PATH 未刷新。" -ForegroundColor Yellow
        Write-Host "    请【关闭本窗口，重新打开 PowerShell，再跑一次本脚本】。" -ForegroundColor Red
        exit 1
    }
    Write-Ok "Node $(node --version) 安装成功"
}

# ---------- 2. Git ----------
Write-Step "检查/安装 Git"
if (Get-Command git -ErrorAction SilentlyContinue) { Write-Ok "Git 已安装: $(git --version)" }
else {
    winget install Git.Git --accept-source-agreements --accept-package-agreements 2>$null
    if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
        Write-Host "    请【关闭本窗口，重新打开 PowerShell，再跑一次本脚本】。" -ForegroundColor Red
        exit 1
    }
    Write-Ok "Git 安装成功"
}

# ---------- 3. Claude Code ----------
Write-Step "安装 Claude Code CLI (国内镜像)"
npm config set registry https://registry.npmmirror.com 2>$null | Out-Null
npm install -g @anthropic-ai/claude-code 2>&1 | Out-Null
$cc = (claude --version 2>$null)
if (-not $cc) { Write-Host "    Claude Code 安装失败，请检查 npm。" -ForegroundColor Red; exit 1 }
Write-Ok "Claude Code $cc"

# ---------- 4. Clone 套件 + 安装 skill ----------
Write-Step "拉取 AI Workflow Kit (Gitee)"
$dest = "$HOME\ai-workflow-kit"
if (Test-Path $dest) { Write-Ok "目录已存在，跳过 clone ($dest)" }
else { git clone -q $RepoUrl $dest; Write-Ok "已 clone 到 $dest" }

Write-Step "安装三件套 skill 到 ~/.claude/skills/"
New-Item -ItemType Directory -Force -Path "$HOME\.claude\skills" | Out-Null
New-Item -ItemType Directory -Force -Path "$HOME\.workbuddy" | Out-Null
foreach ($s in "ima-inbox","feishu-bitable-tasks","group-chat-digest") {
    Copy-Item -Recurse -Force "$dest\skills\$s" "$HOME\.claude\skills\"
}
Write-Ok "ima-inbox / feishu-bitable-tasks / group-chat-digest 已就位"

# ---------- 5. 配置模型 (Magpie) ----------
Write-Step "写入模型配置 (Magpie 中转)"
$settings = @{
    env = @{
        ANTHROPIC_BASE_URL = $MagpieBase
        ANTHROPIC_AUTH_TOKEN = $MagpieToken
        ANTHROPIC_MODEL = $Model
        API_TIMEOUT_MS = "180000"
    }
} | ConvertTo-Json -Depth 3
Set-Content -Path "$HOME\.claude\settings.json" -Value $settings -Encoding UTF8
Write-Ok "settings.json 已写入"

# ---------- 6. 冒烟测试 ----------
Write-Step "冒烟测试：让 Claude Code 回一个字"
$reply = claude -p "只回复两个字：就绪" 2>$null
if ($reply -match "就绪") { Write-Ok "模型链路通！回复: $reply" }
else {
    Write-Host "    冒烟未通过（回复: $reply）。最常见原因：中转不可达/令牌配额。" -ForegroundColor Yellow
    Write-Host "    可先跳过，继续完成账号步骤后再试。" -ForegroundColor Yellow
}

# ---------- 7. 记忆文件骨架 ----------
if (-not (Test-Path "$HOME\.workbuddy\MEMORY.md")) {
    Write-Step "生成记忆文件骨架"
    @"
# 个人 AI 工作流记忆
owner: $(Read-Host "你的称呼(回车默认: 用户)")
created: $(Get-Date -Format "yyyy-MM-dd")
agent: claude-code (Windows)

workflow_installed:
  - group-chat-digest
  - ima-inbox
  - feishu-bitable-tasks

ima_knowledge_bases:
  inbox: { name: 待阅读, id: PENDING_IMA_SETUP }
  archive: { name: 未建, id: null }

feishu_bitable:
  app_token: PENDING_FEISHU_SETUP
  table_id: PENDING_FEISHU_SETUP
  table_name: AI 任务表
  rule: 只填标题和描述；状态默认待办

habits:
  - 转发干净链接=存库，静默收件
  - 转发群聊记录=总结+行动项入表+顺手入库
  - AI 创建任务只填标题和描述
"@ | Set-Content -Path "$HOME\.workbuddy\MEMORY.md" -Encoding UTF8
    Write-Ok "MEMORY.md 已生成"
}

# ---------- 完成 ----------
Write-Host "`n========================================" -ForegroundColor Green
Write-Host "  安装完成！接下来只剩 2 个扫码步骤：" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host ""
Write-Host "  [1] 飞书（3 分钟）" -ForegroundColor White
Write-Host "      打开 https://open.feishu.cn/app → 扫码登录你的小号 →" -ForegroundColor Gray
Write-Host "      创建企业自建应用 → 把 App ID 和 App Secret 发给助手" -ForegroundColor Gray
Write-Host ""
Write-Host "  [2] ima（1 分钟）" -ForegroundColor White
Write-Host "      手机 ima App 登录小号 → 建知识库「待阅读」→ 告诉助手" -ForegroundColor Gray
Write-Host ""
Write-Host "  完成后对助手说：『账号好了，继续验收』" -ForegroundColor Cyan
Write-Host ""
