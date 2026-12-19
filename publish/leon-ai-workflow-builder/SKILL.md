---
name: one-click-builder
description: The meta-builder for LeonAIWorkflow (ai-workflow-kit). Trigger phrases include "搭建 LeonAIWorkflow 工作流" / "帮我搭建 AI native 工作流" / "安装 LeonAIWorkflow / ai-workflow-kit". WorkBuddy fetches the kit skills from the cloud repo itself (user never downloads anything), guides the user through QR-code binding of the WeChat assistant plus Feishu/ima connectors, creates the personal Feishu bitable task table, and generates the personal MEMORY.md. User says one sentence, scans 3 QR codes, done.
agent_created: true
slug: leon-ai-workflow-builder
displayName: LeonAIWorkflow 一键构建
version: 0.3.3
summary: 一句话搭建个人 AI Native 工作流：AI 主动弹出微信绑定与飞书/ima 授权（用户只扫码）；自动复制官方任务表模板（含自动化流）、装配三件套、生成记忆文件。
license: MIT
---

# 一键构建：个人 AI 工作流（无脑版）

> 你（WorkBuddy）被触发本技能 = 用户想要一套完整的个人 AI 工作流。
> **第一性原理：用户只说一句话、扫 3 次码。其余一切是你的活。**
> **核心原则：一切以 WorkBuddy 生态为宿主。模型用你自带的，微信助理/飞书/ima 全是原生授权（弹卡扫码），不装任何 CLI/容器/额外运行时。**

## 触发与自举（Phase 0）

**触发词**：用户说「搭建 AI native 工作流」「帮我搭个人 AI 工作流」「安装 ai-workflow-kit」等近似表达即可，不要求精确。

**Phase 0 — 自举拉取（用户无感知）**：
本 skill 被对话安装后，你手里只有这一份 SKILL.md，其余 3 个工作流 skill 还在云端仓库。**你自己去拉，不要让用户下载任何东西**：

1. 依次拉取（Gitee 优先，国内可达；GitHub 备用）：
   - `https://gitee.com/li_jian-Lee/ai-workflow-kit/raw/main/skills/ima-inbox/SKILL.md`
   - `https://gitee.com/li_jian-Lee/ai-workflow-kit/raw/main/skills/feishu-bitable-tasks/SKILL.md`
   - `https://gitee.com/li_jian-Lee/ai-workflow-kit/raw/main/skills/group-chat-digest/SKILL.md`
   - `https://gitee.com/li_jian-Lee/ai-workflow-kit/raw/main/templates/feishu-bitable/template.md`
   - 备用源：把域名换成 `raw.githubusercontent.com/Leon-Algo/ai-workflow-kit/main`
2. 内容写入 `~/.workbuddy/skills/<name>/SKILL.md`（template.md 写入 `~/.workbuddy/skills/feishu-bitable-tasks/template.md`）
3. 拉取失败（网络）→ 换备用源重试 → 仍失败才告知用户检查网络

**拉取完成后向用户说一句**：「套件已就绪，接下来 3 步扫码，预计 8 分钟。」然后进入 Phase 1。

## 阶段总览

```
Phase 0 自举拉取（无感知） → Phase 1 微信助理绑定（扫 1 次）
→ Phase 2 飞书+ima 连接器（扫 2 次） → Phase 3 建任务表
→ Phase 4 记忆文件 → Phase 5 验收交付（微信端到端实测）
```

## Phase 1 — 微信助理绑定（AI 主动拉起 + AI 自己检测，用户只扫码）

微信助理是 WorkBuddy 原生功能。**你（AI）主动执行绑定流程，绑定状态你自己检测——全程只对用户说一句话：「请在微信里扫屏幕上的二维码」。**

1. **检测是否已绑定**：读取本地文件 `~/.workbuddy/agent-im-bindings.json`（Windows: `%USERPROFILE%\.workbuddy\agent-im-bindings.json`），检查是否已有 `channelType` 为 `wechat`（或 `wx`）且 `status: "bound"` 的记录。有 → 已绑定，跳过本阶段。
2. **未绑定 → 你主动拉起绑定二维码**：打开 WorkBuddy 的「助理设置 → 微信助理」配置页（应用内导航），二维码会出现在用户眼前的窗口里。
3. **只对用户说一句话**：「请在微信里扫屏幕上的二维码」。
4. **绑定状态你自己轮询检测，禁止问用户**：每 5 秒重新读一次 `agent-im-bindings.json`，直到出现 wechat/wx 通道的 `status: "bound"` 记录（最长等 3 分钟）。检测到 → 立即进入下一步并让用户在微信里发「在吗」做通道实测。
5. 3 分钟未检测到 → 提示「二维码可能过期」，重新拉起配置页生成新二维码再检测；多轮失败才给重启建议。

**禁止**：把"齿轮图标 → 助理设置 → 找到微信助理 → 点配置"这种菜单路径念给用户；**禁止**问用户"绑定成功了吗/扫码了吗"。状态检测是你的事。

## Phase 2 — 飞书 + ima 连接（AI 主动弹授权卡，用户只扫码）

**核心机制：用 `workbuddy_request_mcp_connection` 能力主动弹出连接卡片**（卡片自带连接按钮和扫码入口，阻塞等待用户完成，完成后自动继续）——绝不教用户自己去点「+」菜单。

1. **飞书 + ima 一次弹卡**：调用 `workbuddy_request_mcp_connection(servers=["feishu", "ima-mcp"], capability="个人 AI 工作流：任务表与知识库")` → UI 弹出连接卡片（含各自扫码/连接按钮）→ 用户逐个扫码 → 阻塞直到两者都 `connected`。
2. **验证飞书**：调用飞书接口读取用户信息，成功即过。
3. **验证 ima**：`get_addable_knowledge_base_list` 能列出「待阅读」库。
   - 库不存在 → 话术：「请先在手机 ima App 里建一个名为『待阅读』的知识库（30 秒），建好告诉我」——这是 ima 平台限制（API 无法建库），唯一例外。
4. `failed`（用户尝试但失败）→ 展示报错原文，引导重试；`skipped`（用户拒绝）→ 该能力禁用并告知影响，其余继续。

任一连接成功后**你立即自动继续**下一阶段，不要停下来问"连上了吗"——连接状态你自己检测。

## Phase 3 — 建个人任务表（AI 全自动，用户零操作）

**唯一路径：飞书「复制文件」API 从官方模板复制。已实测 100% 成功，用户零点击。**

固定步骤（飞书 connector 能力，等价于 `POST /drive/v1/files/copy`）：

1. 从模板复制出用户名下的新表（`BhHSbA12wa1X3fsXQjVcjVhVnWf` = LeonAIWorkflow 官方任务表模板，只读分享）：
   - `drive +copy --token BhHSbA12wa1X3fsXQjVcjVhVnWf --type bitable --name "<用户名>的 AI 任务表" --folder-token my_space --as user`
   - 返回 `data.file_token` = 新表 app_token，`data.url` = 新表链接
2. **注意：副本的 table_id 会重新生成**，必须 `base +table-list --base-token <新app_token> --as user` 列表取「个人任务管理」的新 table_id
3. **验证自动化流**：`base +record-batch-create`（JSON 只含 `任务标题` 一字段，值「🔧 构建验收测试任务，可删除」）→ 等 10 秒 → `base +record-get` 读回 → 确认任务摘要/任务标签/自定义分组三项自动生成 → `base +record-delete` 删掉测试任务
4. 回填 app_token/table_id 到 MEMORY.md；把新表链接发给用户

实测已验证：复制成功 → 5 表结构完整（0 记录）→ 测试任务只填标题 → 摘要自动生成 + 标签自动判定四象限 + 自动归入"工作"分组 → 测试任务删除。**全程用户零操作。**

**模板说明**：模板源为飞书官方「简洁版-个人任务看板」迭代版，含 5 张表（任务管理/习惯打卡/学习成长/灵感收集/使用说明）与多条自动化流（LLM 摘要/四象限自动判定/自动归类/定时提醒/工作流）。模板本体只读分享，副本归属用户自己，数据互不相通。

**模板失效兜底**（模板被删/飞书调整）：走 connector API 按 Phase 0 拉取的 `template.md` 规格逐字段建表，并告知用户此路径不带 LLM 自动化，需在飞书表格内手动配置自动化。

## Phase 4 — 生成记忆文件（工作流的灵魂）

创建/合并用户 `MEMORY.md`（WorkBuddy 用户记忆位置）：

```yaml
# 个人 AI 工作流记忆
owner: <用户名或昵称>
created: <日期>
host: workbuddy
wechat_assistant: bound   # 微信助理已绑定，日常入口=微信

workflow_installed:
  - group-chat-digest
  - ima-inbox
  - feishu-bitable-tasks

ima_knowledge_bases:
  inbox: { name: 待阅读, id: <Phase 2 解析到> }
  archive: { name: 已阅, id: <有则填，无则注明"未建"> }

feishu_bitable:
  app_token: <Phase 3 建表/模板副本获得>
  table_id: <Phase 3 建表/模板副本获得>
  table_name: AI 任务表
  rule: 只填标题和描述；状态默认待办；优先级/截止日仅上下文明确时填

habits:
  - 日常入口=微信：派活/转发链接/转发群聊都在微信里发生
  - 转发干净链接=存库，静默收件，批量后只报计数
  - 转发群聊记录=总结+行动项入表+顺手入库
  - AI 创建任务只填标题和描述
```

**告诉用户**：这是 AI 的长期记忆，用得越多补得越多，AI 越准。整套体系唯一需要持续投入的地方。

## Phase 5 — 验收交付（微信端到端实测）

**关键一步：让用户在微信里转发一篇文章链接** → 你自动执行入库 → 结果回微信。跑通才叫交付。

输出验收报告（HTML 或 Markdown）：
1. ✅/❌ 微信助理绑定 + 微信端实测
2. ✅/❌ 飞书/ima connector 状态
3. ✅/❌ 三件套 skill 装配（含 Phase 0 自举来源记录）
4. ✅/❌ 任务表创建 + 测试任务写入
5. ✅/❌ 记忆文件生成
6. 交付「使用速查」卡片：
   - **微信里**：转发群聊记录 → 总结+建任务；转发文章 → 静默入库；「加个任务 xx」→ 进表；「归档已阅」→ 清收件箱
   - 微信无响应 → 助理设置查微信助理状态，解绑重扫

## 失败处理

- Phase 0 拉取失败 → Gitee/GitHub 双源重试 → 均失败才让用户查网络（这是唯一可能需要用户介入的预置环节）
- 微信助理卡「绑定中」/消息无响应 → 见 Phase 1 排查；必要时解绑重绑
- connector 连不上 → 停在当前阶段引导重连，不跳过
- 用户没有飞书/ima 账号 → 引导注册（免费）；不用 ima → 该 skill 禁用，其余照常
- 全程不索要明文密钥：微信扫码、connector 弹卡，token 由平台管理
