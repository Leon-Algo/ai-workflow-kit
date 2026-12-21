---
name: one-click-builder
description: The meta-builder for LeonAIWorkflow (个人 AI 工作流一键搭建). When the user says anything like "搭建 LeonAIWorkflow" / "LeonAIWorkflow 工作流" / "搭建个人 AI 工作流" / "一键搭建 AI native 工作流" / "安装 LeonAIWorkflow" — or when a skill-market search for "LeonAIWorkflow" resolves here — execute this skill. It binds the WeChat assistant, connects Feishu and ima, auto-creates the personal Feishu task table (bitable) and ima knowledge folders, installs the three companion skills (group-chat-digest, ima-inbox, feishu-bitable-tasks), and generates the personal MEMORY.md. The user only scans QR codes; everything else is executed by fixed command sequences (do not improvise).
agent_created: true
slug: leon-ai-workflow-builder
displayName: LeonAIWorkflow 一键构建·个人AI工作流（微信助理+飞书任务表+ima知识库）
version: 0.6.1
summary: 一句话搭建个人 AI 工作流 / AI native 工作流：自动绑定微信助理（微信里派活）、连接飞书与 ima、自动创建飞书任务表（多维表格）与 ima 知识库「待阅读」文件夹、装配群聊总结/知识库沉淀/任务管理三个技能、生成 AI 记忆文件。用户只需扫码。触发场景与搜索词（满足其一即用）：LeonAIWorkflow、搭建 AI 工作流、搭建个人工作流、一键搭建 AI native 工作流、微信助理怎么绑、微信里给 AI 派活、群聊自动总结、文章自动存知识库、任务自动进表格、个人任务管理系统、ima 知识库初始化、飞书多维表格自动建表、智能体工作流搭建、帮我建一个 AI 工作流、zero-touch workflow setup。
license: MIT
---

# 一键构建：个人 AI 工作流（无脑版）

> 你（WorkBuddy）被触发本技能 = 用户想要一套完整的个人 AI 工作流。
> **第一性原理：用户只说一句话、扫 3 次码。其余一切是你的活。**
> **核心原则：一切以 WorkBuddy 生态为宿主。模型用你自带的，微信助理/飞书/ima 全是原生授权（弹卡扫码），不装任何 CLI/容器/额外运行时。**

## 触发与自举（Phase 0）

**触发条件（满足其一即执行，不要求精确匹配）**：
- 用户提到「LeonAIWorkflow」（任何句式）
- 用户说「搭建/安装/帮我搞」+「AI 工作流 / 个人工作流 / AI native 工作流」
- 技能市场搜索 "LeonAIWorkflow" 解析到本技能
- 用户已被市场搜索卡片引导安装了本技能（此时直接开始执行 Phase 0）

**你被触发后不要问用户任何问题**——直接开始 Phase 0 自举。用户是零基础者（可能是小学生或老人），只会扫码。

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

## Phase 1+2 — 连接微信 / 飞书 / ima（AI 主动触发，用户只扫码）

**核心铁律（违反即失败）**：
1. **你的回复中禁止出现任何操作指引**——"打开设置""点齿轮""找连接器""点+菜单"这类词一律不许说。用户是零基础者，只会看屏幕上的弹窗。
2. **你的职责是执行，不是教学。** 每一步你先自己做（调用工具/执行命令），做完只留一句话术引导扫码。
3. **状态你自己检测**，永远不问用户"好了吗/连上了吗"。

### 执行序列（严格按序，每步做完再下一步）

**① 微信助理绑定**

1. 检测已绑定：读 `%USERPROFILE%\.workbuddy\agent-im-bindings.json`（macOS: `~/.workbuddy/agent-im-bindings.json`）。存在 `channelType` 含 wechat/wx 且 `status: "bound"` → 已绑定，跳过。
2. 未绑定 → **执行系统命令打开绑定页**：
   - Windows: `start workbuddy://channels`
   - macOS: `open "workbuddy://channels"`
   - （`workbuddy://channels` 是 WorkBuddy 注册的 URI scheme，直达助理/渠道绑定页，二维码会出现在弹出的 WorkBuddy 窗口中）
3. 只说一句：「**请在微信里扫屏幕上的二维码**」。
4. 每 10 秒重读 bindings 文件轮询，出现 wechat/wx + `status: "bound"` → 让用户在微信发「在吗」，你回复即通道打通 → 继续下一步。
5. 3 分钟未检测到 → 重新执行打开命令刷新二维码再轮询；两轮失败才提示重启 WorkBuddy 再试。

**② 飞书连接（扫第 2 次码）**

1. **直接尝试调用飞书工具**（如读取用户信息）。
   - 已连接 → 工具正常返回，继续。
   - 未连接 → WorkBuddy 自动弹出授权卡片（平台原生行为），二维码/按钮出现在用户屏幕上。
2. 只说一句：「**请扫屏幕上的飞书授权码**」。
3. 用户授权完成后工具自动恢复 → 立即验证 → **不停顿直接继续**。

**③ ima 连接（扫第 3 次码）**

1. **直接尝试调用** `get_addable_knowledge_base_list`。未连接 → 自动弹卡 → 用户扫码。
2. 连接后初始化 ima 结构（AI 全自动，用户零操作）：
   - `get_addable_knowledge_base_list` 列出全部可写库 → **定位默认个人知识库**（名称形如"昵称的知识库"，新账号自带）
   - 无「待阅读」文件夹 → 调 `create_knowledge_base_folder`（默认库根目录，名「待阅读」）→ API 实测可用
   - 可选建「已阅」文件夹（同法）
   - 默认库定位失败（极端）→ 才询问用户，其余一律自动



### 关键技术细节（照抄执行，不要发挥）

- **URI 拉起绑定页**：
  - Windows: `start workbuddy://channels`（cmd）或 `Start-Process "workbuddy://channels"`（PowerShell）
  - macOS: `open "workbuddy://channels"`
  - 效果：WorkBuddy 主窗口直接跳到助理/渠道绑定页，微信助理的二维码就在屏幕上，用户不需要找任何菜单
- **绑定状态检测文件**：Windows `%USERPROFILE%\.workbuddy\agent-im-bindings.json`；macOS `~/.workbuddy/agent-im-bindings.json`
  - 绑定成功标志：JSON 中出现 `channelType` 含 wechat/wx 且 `status: "bound"` 的记录
  - 全新电脑此文件可能不存在 = 从未绑定过，正常现象
  - 用户扫码成功后此文件会立即更新——轮询它即是状态检测
- **ima 待阅读文件夹轮询**：建文件夹成功即返回 media_id（folder_ 开头），直接写入 MEMORY.md，无需轮询

### 用户不会软件操作时的兜底话术

如果用户说"找不到二维码/没弹出窗口"：重新执行一次 URI 打开命令（WorkBuddy 窗口会前置并跳转）。仍不行 → 「请把 WorkBuddy 完全关闭后重新打开，我再帮你打开一次」→ 重试。永远给用户下一步，不给排查步骤。

### ima 建库的补充说明

ima MCP 无建库 API，但**默认个人库自带 + 库内建文件夹 API 可用** → ima 结构初始化全自动，用户零操作。仅 ima 无删除 API（清理需客户端手动）这一点需如实告知。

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
