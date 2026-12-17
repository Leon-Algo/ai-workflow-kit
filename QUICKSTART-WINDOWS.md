# 新电脑验收速查（Windows）

> 目标：新 Windows 电脑上，从零到"整个工作流跑通"，**你只做 4 步**。

## 第 0 步：网络前提

新电脑与 `192.168.100.8`（Mac，模型中转所在）**同一局域网**。Mac 上 colima/docker 在运行（我这边已确认开机自启状态可用）。

## 第 1 步：跑一键脚本（约 10 分钟，全自动）

1. 新电脑打开 PowerShell（普通权限即可）
2. 执行：

```powershell
# 先允许本会话执行脚本
Set-ExecutionPolicy -Scope Process Bypass -Force

# 一键安装（国内源，全自动：Node + Git + Claude Code + 套件 + 三件套 skill + 模型配置 + 冒烟）
iex (iwr "https://gitee.com/li_jian-Lee/ai-workflow-kit/raw/main/scripts/setup-windows.ps1").Content
```

> 如果 `iex (iwr ...)` 因为 Gitee raw 跳转拿不到内容，退化为两行：
> ```powershell
> git clone https://gitee.com/li_jian-Lee/ai-workflow-kit.git ~/ai-workflow-kit
> powershell -ExecutionPolicy Bypass -File ~/ai-workflow-kit/scripts/setup-windows.ps1
> ```

脚本结束时你会看到绿色「安装完成」+ 剩余 2 个扫码步骤的提示。

## 第 2 步：飞书扫码（3 分钟）

1. 浏览器打开 https://open.feishu.cn/app → **用小号飞书 App 扫码登录**
2. 创建企业自建应用（名字随意）
3. 「凭证与基础信息」复制 **App ID** 和 **App Secret**
4. 「权限管理」开通 `bitable:app` → 发布应用
5. **把 App ID 和 App Secret 发给助手**

## 第 3 步：ima 扫码（1 分钟）

1. 手机 ima App 用**小号微信**登录
2. 知识库 → 新建 → 名字「待阅读」
3. **告诉助手"ima 库建好了"**

## 第 4 步：对助手说

> 账号好了，继续验收

之后全部自动：助手建表 → 写测试任务 → 回填记忆 → 让小号 AI 真实跑一次"群聊总结 → 建任务 → 入库" → 出最终验收报告。

---

## 验收标准（过/不过的判据）

| 检查项 | 通过标准 |
|---|---|
| 脚本冒烟 | Claude Code 回复"就绪" |
| 飞书建表 | 任务表出现 7 字段 + 1 条测试任务 |
| ima 入库 | 「待阅读」库新增 1 条测试链接 |
| 闭环 | 粘贴一段群聊记录 → AI 返回总结 + 行动项 2 条进表 + 链接 2 条入库 |
| 报告 | 助手给出最终 HTML 验收报告，全绿 |
