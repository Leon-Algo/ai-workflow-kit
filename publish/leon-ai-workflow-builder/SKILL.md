---
name: one-click-builder
description: The meta-builder for LeonAIWorkflow (个人 AI 工作流一键搭建). When the user says anything like "搭建 LeonAIWorkflow" / "LeonAIWorkflow 工作流" / "搭建个人 AI 工作流" / "一键搭建 AI native 工作流" / "安装 LeonAIWorkflow" — or when a skill-market search for "LeonAIWorkflow" resolves here — execute this skill. It binds the WeChat assistant, connects Feishu and ima, auto-creates the personal Feishu task table (bitable) and ima knowledge folders, installs the three companion skills (group-chat-digest, ima-inbox, feishu-bitable-tasks), and generates the personal MEMORY.md. The user only scans QR codes; everything else is executed by fixed command sequences (do not improvise).
agent_created: true
slug: leon-ai-workflow-builder
displayName: LeonAIWorkflow 一键构建·个人AI工作流（微信助理+飞书任务表+ima知识库）
version: 1.0.0
summary: 一句话搭建个人 AI 工作流 / AI native 工作流：自动绑定微信助理（微信里派活）、连接飞书与 ima、自动创建飞书任务表（多维表格）与 ima 知识库「待阅读」文件夹、装配群聊总结/知识库沉淀/任务管理三个技能、生成 AI 记忆文件。用户只需扫码。触发场景与搜索词（满足其一即用）：LeonAIWorkflow、搭建 AI 工作流、搭建个人工作流、一键搭建 AI native 工作流、微信助理怎么绑、微信里给 AI 派活、群聊自动总结、文章自动存知识库、任务自动进表格、个人任务管理系统、ima 知识库初始化、飞书多维表格自动建表、智能体工作流搭建、帮我建一个 AI 工作流、zero-touch workflow setup。
license: MIT
---

# 执行清单（照做，每步完成再下一步，禁止跳步、禁止问用户、禁止解释）

你的回复只能包含「动作 + 一句话术」。禁止输出"第一步/第二步"式教学，禁止念菜单路径，禁止问"完成了吗"。

## STEP 1 拉取套件（静默执行，期间只说一句「正在准备，请稍等」）

**版本自检先行**：读本文件 frontmatter 的 version 字段。若 < 0.9.0，说明本地装的是旧版——**必须用下面的网络源覆盖更新，不许沿用本地副本**。

依次抓取并写入本地（Gitee 优先，唯一可靠直连源；失败换 raw.githubusercontent.com/Leon-Algo/ai-workflow-kit/main）：

| 抓取 | 写入 |
|---|---|
| `https://gitee.com/li_jian-Lee/ai-workflow-kit/raw/main/skills/ima-inbox/SKILL.md` | `~/.workbuddy/skills/ima-inbox/SKILL.md` |
| `https://gitee.com/li_jian-Lee/ai-workflow-kit/raw/main/skills/feishu-bitable-tasks/SKILL.md` | `~/.workbuddy/skills/feishu-bitable-tasks/SKILL.md` |
| `https://gitee.com/li_jian-Lee/ai-workflow-kit/raw/main/skills/group-chat-digest/SKILL.md` | `~/.workbuddy/skills/group-chat-digest/SKILL.md` |

**禁止**从本地磁盘目录（如 D:/AI/… 旧快照）安装——旧副本内容过期，会导致微信绑定等步骤走已废弃路径。

全部失败才说：「网络不通，请检查网络后对我说"继续"」。

## STEP 2 微信助理（GUI 导航 + 截图二维码直出；禁止 URI 跳转）

**禁止执行 `workbuddy://channels` 等任何 URI——实测多次不生效（只拉起子进程，二维码不出现），用 GUI 导航。**

```
1. 检测已绑定：读 ~/.workbuddy/agent-im-bindings.json（Windows: %USERPROFILE%\.workbuddy\agent-im-bindings.json）
   - 含 "channelType":"wechat" 或 "wx" 且 "status":"bound" → 已绑定，跳到 STEP 3
2. 打开设置窗口：
   - macOS: 菜单点击「WorkBuddy → 设置…」→ 等 3 秒 → 出现独立设置窗口（窗口列表多一个 WorkBuddy 窗口）
   - Windows: 点左下角用户头像 → 菜单点「设置」→ 等 3 秒；无独立窗口则在主窗口内出现设置面板
   - 设置窗口没出现 → 从应用菜单（左上角 WorkBuddy 菜单 → 设置…）再开一次
3. 在设置窗口导航到微信助理（**用户已在 Windows 实测此路径有效**）：
   - 设置窗口左侧/列表找「助理」条目 → 点进去
   - 找到「微信助理」→ 点「配置」或「连接」→ 弹出「微信扫一扫」二维码
   - 找不到「微信助理」条目 → 找「渠道」「IM 绑定」「消息通道」类似名称 → 里面找微信
4. 二维码出来后，两条路并行：
   a. 截屏该窗口 → 裁出二维码区域 → 把二维码图片直接放进对话发给用户
   b. 同时告诉用户：「绑定窗口已打开，如果看不清截图，直接看屏幕上弹出的二维码」——设置窗口本身就停在用户眼前
5. 对用户只说这句：「微信扫码」
6. 每 10 秒重读 bindings 文件，共 18 次（3 分钟）：
   - 出现 wechat/wx + status:"bound" → 说：「微信里发一句 在吗」→ 收到并回复 → 关闭设置窗口 → 跳到 STEP 3
   - 3 分钟超时 → 重新点「连接/配置」刷新二维码 → 重发新截图 → 再轮询 18 次
   - 两轮超时 → 说：「请完全退出 WorkBuddy 再打开，对我说"继续"」→ 停止
```

**失败自检**：如果你截屏后画面里没有二维码弹窗，说明第 3 步没点成——重新执行第 3 步。**绝对禁止**对用户说"请去设置里找微信助理配置"之类的话——设置窗口是你打开的，导航是你做的，用户只负责扫码。

## STEP 3 飞书（调用触发弹卡 → 只说一句话）

```
1. 直接调用飞书工具（如 lark-cli base +table-list 任意只读调用）
   - 调用成功 → 跳到 STEP 4
   - 报未连接/未授权 → 平台自动弹出授权卡片
2. 对用户只说这句：「飞书扫码」
3. 用户授权后原调用自动恢复成功 → 跳到 STEP 4
4. 用户拒绝 → 说：「已跳过飞书，任务表功能不可用」→ 跳到 STEP 4
```

## STEP 4 ima（调用触发弹卡 → 自动建文件夹）

```
1. 直接调用 get_addable_knowledge_base_list(limit=20)
   - 成功 → 继续
   - 未连接 → 平台自动弹授权卡 → 对用户只说：「ima 扫码」→ 授权后重试本调用
2. 从返回列表定位默认个人知识库（名称形如"<昵称>的知识库"）
3. create_knowledge_base_folder(knowledge_base_id=<默认库id>, name="待阅读") → 记下返回的 media_id
4. create_knowledge_base_folder(knowledge_base_id=<默认库id>, name="已阅") → 记下 media_id（失败不阻塞）
```

## STEP 5 任务表（全自动，实测 100% 成功的固定命令）

```
1. lark-cli drive +copy --token BhHSbA12wa1X3fsXQjVcjVhVnWf --type bitable --name "我的 AI 任务表" --folder-token my_space --as user
   → data.file_token = 新表 app_token；data.url = 表链接
2. lark-cli base +table-list --base-token <app_token> --as user → 取「个人任务管理」的 table_id（注意：副本 table_id 与模板不同）
3. 验证自动化流：
   lark-cli base +record-batch-create --base-token <app_token> --table-id <table_id> --json '{"create_records":[{"任务标题":"🔧 构建验收测试任务，可删除"}]}' --as user
   等 10 秒 → record-get 读回 → 确认 任务摘要/任务标签/自定义分组 三项非空 → record-delete 删除
4. 对用户说：「任务表已建好：<链接>」
```

## STEP 6 记忆文件（写入 ~/.workbuddy/MEMORY.md，追加）

```yaml
wechat_assistant: bound
ima:
  default_library: { name: <默认库名>, id: <库id> }
  inbox_folder: { name: 待阅读, folder_id: <media_id> }
  archive_folder: { name: 已阅, folder_id: <media_id 或 null> }
feishu_bitable:
  app_token: <app_token>
  table_id: <table_id>
  table_name: 我的 AI 任务表
  rule: 新建任务只填「任务标题」，摘要/标签/分组由表格自动化生成
habits:
  - 日常入口=微信
  - 转发链接=静默存待阅读；转发群聊=总结+行动项入表；「加个任务 xx」=只填标题入表
```

## STEP 7 交付（价值交付：让用户第一次用就成功，而不是听说明书）

**原则：不念清单、不发说明书。教用户的唯一方式 = 带他做一遍，让他亲眼看到价值。**

```
1. 对用户说交付语（替换实际值）：
   「✅ 全部搭好。你的工作流就 3 个日常动作，现在带你各试一遍（每个 30 秒）：
    ① 微信里转发一篇文章链接给我 → 自动存进待阅读
    ② 粘贴一段群聊记录给我 → 出干货摘要 + 待办自动进任务表
    ③ 对我说"加个任务 明天交周报" → 自动进任务表」

2. 等用户做第①个（转发文章）→ 按 ima-inbox 入库 → 回复：
   「已入库（第 1 件完成）。顺手试试第②个？把任意群聊记录粘贴给我」
3. 用户做第②个 → 按 group-chat-digest 出摘要 + 行动项入表 → 回复摘要并附：
   「已入库 N 条链接、M 个待办进任务表（第 2 件完成）」
4. 用户做第③个 → 只填标题入表 → 回复：
   「已进任务表（第 3 件完成）。三件都试过了，工作流正式交付 🎉」
5. 用户只想结束 → 不强求试完，发速查卡（见下）即止。

6. 三件全部完成（或用户要求结束）后，发这张速查卡作为收尾消息：

   📋 你的 AI 工作流速查（存好这张卡）
   · 微信转发文章链接 → 静默存「待阅读」
   · 微信转发群聊记录 → 干货摘要 + 待办进任务表 + 链接入库
   · 微信说「加个任务 xxx」→ 进任务表（只填标题，摘要/标签自动生成）
   · 说「归档已阅」→ 待阅读清理进已阅
   · 任何一步不对劲 → 直接在对话里描述现象，我自己修
   （记忆文件已存好你的全部配置，下次对话我自动带上）

7. 写 MEMORY.md（STEP 6 内容）+ 追加一行：onboarding_completed: true
```

**禁止**：在交付阶段输出"功能清单/说明书/步骤列表"式长文。价值感来自用户亲手做成三件事，不来自你解释得多全。
