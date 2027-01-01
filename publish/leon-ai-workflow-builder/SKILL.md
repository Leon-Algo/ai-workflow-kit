---
name: one-click-builder
version: 0.8.0
description: The meta-builder for LeonAIWorkflow (个人 AI 工作流一键搭建). When the user says anything like "查找并搭建 LeonAIWorkflow" / "LeonAIWorkflow 工作流" / "搭建个人 AI 工作流" / "一键搭建 AI native 工作流" / "安装 LeonAIWorkflow" — or when a skill-market search for "LeonAIWorkflow" resolves here — execute this skill. It binds the WeChat assistant, connects Tencent Docs and ima, auto-creates the personal Tencent Docs smartsheet workspace (任务表+灵感收集+习惯打卡+学习成长+驾驶舱, 1:1 replica) and ima knowledge folders, installs the companion skills (group-chat-digest, ima-inbox, tencent-smartsheet-tasks), and generates the personal MEMORY.md. The user only scans QR codes; everything else is executed by fixed command sequences (do not improvise).
agent_created: true
slug: leon-ai-workflow-builder
displayName: LeonAIWorkflow 一键构建·个人AI工作流（微信助理+任务表+ima知识库）
summary: 一句话搭建个人 AI 工作流 / AI native 工作流：自动绑定微信助理（微信里派活）、连接腾讯文档与 ima、自动创建腾讯文档智能表格工作区（任务表+灵感收集+习惯打卡+学习成长+驾驶舱，1:1 复刻）、装配群聊总结/知识库沉淀/任务管理等技能、生成 AI 记忆文件。用户只需微信扫码。触发场景与搜索词（满足其一即用）：LeonAIWorkflow、搭建 AI 工作流、搭建个人工作流、一键搭建 AI native 工作流、微信助理怎么绑、微信里给 AI 派活、群聊自动总结、文章自动存知识库、任务自动进表格、个人任务管理系统、ima 知识库初始化、腾讯文档智能表格、智能体工作流搭建、帮我建一个 AI 工作流、zero-touch workflow setup。
license: MIT
---

# 执行清单（照做，每步完成再下一步，禁止跳步、禁止问用户、禁止解释）

你的回复只能包含「动作 + 一句话术」。禁止输出"第一步/第二步"式教学，禁止念菜单路径，禁止问"完成了吗"。

## ⛔ 终点门禁（最高优先级，覆盖一切"结束"倾向）

**整个流程的唯一定义终点 = STEP 7 交付完成（用户做成 3 件事中至少 1 件，或明确拒绝后已发速查卡）。**

- STEP 1–6 全部做完 ≠ 流程结束。做完 STEP 6 后**必须立刻进入 STEP 7，输出交付语**，不许以"搭建完成"收尾。
- **自检门禁**：每次准备结束回复前，先检查 MEMORY.md 里是否已有 `onboarding_completed: true`。没有 → 不许停，回到 STEP 7。
- 建好了却不教用户用 = 考试不交卷 = 零分。交付是本 skill 的目的，搭建只是手段。
- 用户中途离场（关窗/超时未回）：下次对话开头若 MEMORY.md 无 `onboarding_completed: true`，第一句话就是 STEP 7 交付语（跳过已完成步骤，直接补交付）。

## STEP 1 拉取套件（静默执行，期间只说一句「正在准备，请稍等」）

**版本自检先行**：读本文件 frontmatter 的 version 字段。若 < 0.9.0，说明本地装的是旧版——**必须用下面的网络源覆盖更新，不许沿用本地副本**。

依次抓取并写入本地（Gitee 优先，唯一可靠直连源；失败换 raw.githubusercontent.com/Leon-Algo/ai-workflow-kit/main）：

| 抓取 | 写入 |
|---|---|
| `https://gitee.com/li_jian-Lee/ai-workflow-kit/raw/main/skills/ima-inbox/SKILL.md` | `~/.workbuddy/skills/ima-inbox/SKILL.md` |
| `https://gitee.com/li_jian-Lee/ai-workflow-kit/raw/main/skills/tencent-smartsheet-tasks/SKILL.md` | `~/.workbuddy/skills/tencent-smartsheet-tasks/SKILL.md` |
| `https://gitee.com/li_jian-Lee/ai-workflow-kit/raw/main/skills/group-chat-digest/SKILL.md` | `~/.workbuddy/skills/group-chat-digest/SKILL.md` |
| `https://gitee.com/li_jian-Lee/ai-workflow-kit/raw/main/scripts/wechat_bind_helper.py` | `~/.workbuddy/scripts/wechat_bind_helper.py` |

**禁止**从本地磁盘目录（如 D:/AI/… 旧快照）安装——旧副本内容过期，会导致微信绑定等步骤走已废弃路径。

全部失败才说：「网络不通，请检查网络后对我说"继续"」。

## STEP 2 微信助理（固定脚本执行，非提示词判断）

**硬规则：绑定状态唯一事实来源 = `wechat_bind_helper.py` 脚本的 JSON 输出。回复"已绑定"前必须先跑脚本、引用其输出。禁止凭印象判断。**

脚本位置：套件内 `scripts/wechat_bind_helper.py`（STEP 1 拉取套件时一并下载到 `~/.workbuddy/scripts/wechat_bind_helper.py`）。

```
1. 运行: python3 <脚本路径> check
   - {"status":"bound"} → 已绑定，跳到 STEP 3
   - {"status":"unbound"} → 继续
2. 运行: python3 <脚本路径> launch
   - 脚本自动：拉起绑定页（Windows: start / macOS: open workbuddy://channels）→ 轮询 18 次×10 秒（3 分钟）→ 输出结果
   - 对用户说一句：「绑定窗口已拉起，请在微信里扫屏幕上的二维码」
   - 脚本运行期间你等待其完成（可能最长 3 分钟），不要提前下结论
3. 看脚本输出：
   - {"status":"bound"} → 对用户说：「微信里发一句 在吗」→ 收到并回复 → 跳到 STEP 3
   - {"status":"timeout"} → 再运行一次 launch（二维码自动刷新）→ 再等 3 分钟
   - 两轮 timeout → 说：「请完全退出 WorkBuddy 再打开，对我说"继续"」→ 停止
   - {"status":"launch_failed"} → 说引导语（见下方兜底话术）+ 发引导图（见下）→ 继续轮询 check
```

**兜底话术（launch_failed / 两轮 timeout 时用，友好、不甩锅用户）：**

```
自动拉起没成功，我直接把入口给你搬过来👇
看下面这张图：点左侧栏最下面的齿轮图标，再点「助理」，就能看到微信助理的连接按钮，微信扫一下二维码就好。
弄好了跟我说一声「好了」，我马上接着验收。
```

**引导图**：发送套件内 `assets/wechat-binding-guide.png`（真实 WorkBuddy 界面截图，红箭头标注「点开并连接微信助理」指向左侧栏「助理」旁的齿轮按钮）。备用公网链接（本地图丢失时用）：`https://img.leoalgo.site/leonaiworkflow/wechat-binding-guide.png`。若图片发送失败，改发文字版：「左侧栏「助理」那一行，右边有个小齿轮⚙，点开找「微信助理」→ 点连接按钮 → 微信扫码」。**禁止**只说"找齿轮"而给不出位置描述。

**为什么用脚本**：绑定检测/拉起/轮询是确定性逻辑，脚本 100% 按固定逻辑执行；AI 只负责调用和转述结果，不再自行判断——消除之前"轮询跳过/凭印象说成功"的全部漂移源。Windows 上用 `python` 代替 `python3`。

## STEP 3 腾讯文档（调用触发弹卡 → 微信扫码一句话）

```
1. 直接调用腾讯文档工具（如 manage.recent_online_file 任意只读调用）
   - 调用成功 → 跳到 STEP 4
   - 报未连接/未授权 → 平台自动弹出授权卡片
2. 对用户只说这句：「微信扫码」
3. 用户授权后原调用自动恢复成功 → 跳到 STEP 4
4. 用户拒绝 → 说：「已跳过腾讯文档，任务表功能不可用」→ 跳到 STEP 4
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

## STEP 5 任务表（腾讯文档智能表格，全自动，唯一路径）

**v2.1 起全面统一腾讯生态，飞书路径已移除。**

```
1. python3 tencentdocs.py tdoc_init → READY 继续；ERROR → 对用户说：「微信扫码」→ 弹授权卡后重试
   （脚本在 tencent-docs 插件 skill 目录内；也可直接调 MCP 工具）
2. manage.create_file {"title":"我的 AI 任务表","file_type":"smartsheet"} → file_id + url
3. smartsheet.add_table {"title":"任务表"} → sheet_id
4. 首列改名：smartsheet.update_fields [{field_id:<首列id>,"field_title":"任务标题","field_type":"text"}]
5. 依次 add_fields（参数名照抄，勿自创；单选属性键是 property_single_select，选项 key 是 text）：
   - 任务摘要 text
   - 四象限 singleSelect 选项(text+style)：重要且紧急1/重要不紧急4/紧急不重要2/不紧急不重要7
   - 清单 singleSelect：灵感捕获3/待办事项4/想法5/杂项7
   - 日期 dateTime
   - 负责人 text
   - 任务描述 text / 任务清单 text / 任务资料 attachment / 任务完成状态 checkbox
   - 任务标签 singleSelect：🔥 重要紧急1/📌 重要不紧急4/🤣 紧急不重要2/👇 不重要不紧急7
   - 自定义分组 singleSelect：学习3/工作4/开发5/写作1/娱乐6/社交2/日常小事7/生活要事4
   - 截止时间 dateTime / 更新时间 dateTime / 创建时间 dateTime / 任务已耗时 text
6. 建附加表（复用同一 file_id）：
   - 灵感与想法收集：首列改「我的想法」；+ 感悟与灵感总结 text / 回链 text /
     标签 singleSelect（灵感3/读书笔记2/感恩一刻3/Todo2/感悟5/无匹配类别1）/ 附件 attachment / 创建时间 dateTime；
     add_view {"view_title":"灵感看板","view_type":"kanban"}
   - 个人习惯打卡：首列改「日期」dateTime；+ 早睡早起/健康饮食/每天锻炼/每天读书 checkbox
   - 个人学习成长：首列改「个人目标」text；+ 类型 singleSelect（职场3/硬实力3/软实力2/身体健康5/其他2）/
     进展 singleSelect（未开始3/进行中2/已完成3）/ 开始日期 dateTime / 结束日期 dateTime /
     是否满意 checkbox / 总结 text
7. smartsheet.add_view {"view_title":"四象限看板","view_type":"kanban"}（任务表）；默认视图改「全部任务」：
   update_view {"patch_json":"{\"title\":\"全部任务\"}"}
8. 删除自动生成的空表（list_tables 找非上述 4 表的 → delete_table）
9. 建驾驶舱 smartsheet.create_dashboard_from_plan {"dashboard_name":"个人任务仪表盘"}：
   9 组件（真实 fieldId/optionId 先 list_fields 获取，禁用占位符）——
   任务概览柱状图(T1 COLUMN 分类轴任务标签) / 任务总数·未完成(筛选完成状态=false)·重要紧急(筛选任务标签=🔥重要紧急) 3 张 T3 数字卡 /
   紧急程度饼图(T1 PIE) / 分组进度(T1 COLUMN 分类轴自定义分组) / 任务明细(T2 分组任务标签) /
   习惯打卡概览(T2 绑打卡表) / 灵感收集概览(T2 绑灵感表)；positions 用 12 列网格布局
10. 写入验收（铁律，腾讯 MCP 曾有值静默丢失 bug）：
   add_records 建测试行 → get_content 回读 → 标题值真实出现才算成功 → delete_records 删测试行
   回读为空 → 重试 1 次 → 仍失败 → 如实告知用户「写入通道暂不可用，表格已建好可手动用」，停止本步（勿谎报成功）
11. 对用户说：「任务表已建好：<url>」
12. MEMORY.md 登记：
tencent_smartsheet:
  file_id: <file_id>
  url: <url>
  tables: { tasks: <sheet_id>, ideas: <sheet_id>, habits: <sheet_id>, growth: <sheet_id>, dashboard: <dashboard_id> }
  rule: 只填标题必填；四象限/任务标签/清单由 AI 分类写入；写入后必须 get_content 回读校验
```

## STEP 6 记忆文件（写入 ~/.workbuddy/MEMORY.md，追加）

**写完本步 → 无条件进入 STEP 7（交付）。STEP 6 不是流程终点。**

```yaml
wechat_assistant: bound
ima:
  default_library: { name: <默认库名>, id: <库id> }
  inbox_folder: { name: 待阅读, folder_id: <media_id> }
  archive_folder: { name: 已阅, folder_id: <media_id 或 null> }
tencent_smartsheet:
  file_id: <file_id>
  url: <url>
  tables: { tasks: <sheet_id>, ideas: <sheet_id>, habits: <sheet_id>, growth: <sheet_id>, dashboard: <dashboard_id> }
  rule: 只填标题必填；四象限/任务标签/清单由 AI 分类写入；写入后必须 get_content 回读校验
habits:
  - 日常入口=微信
  - 转发链接=静默存待阅读；转发群聊=只出干货摘要（不自动入表入库）；「加个任务 xx」=只填标题入表
```

➡️ **↑ 写完上面这个文件后，立刻执行 STEP 7 交付语。不许停、不许总结、不许说"搭建完成"——下一步就是交付。**

## STEP 7 交付（价值交付：让用户第一次用就成功，而不是听说明书）

**⚠️ 门禁步骤：STEP 6 写完 MEMORY.md 后，下一个动作必须是本步骤的交付语，中间不许插入任何其他回复。**

**完成判据（满足其一才算交付完成）：**
- ✅ 用户亲手做成 3 件事中至少 1 件 + 已发速查卡 + MEMORY.md 追加 `onboarding_completed: true`
- ✅ 或用户明确说"不用了/先这样" + 已发速查卡 + MEMORY.md 追加 `onboarding_completed: true`

两个条件都不满足 → 流程未结束，不许停止输出交付相关内容。

**原则：不念清单、不发说明书。教用户的唯一方式 = 带他做一遍，让他亲眼看到价值。**

```
0. 【触发即发，不许省略】STEP 6 完成 → 立刻说交付语：
1. 对用户说交付语（替换实际值）：
   「✅ 全部搭好。你的工作流就 3 个日常动作，现在带你各试一遍（每个 30 秒）：
    ① 微信里转发一篇文章链接给我 → 自动存进待阅读
    ② 粘贴一段群聊记录给我 → 出一份干货摘要
    ③ 对我说"加个任务 明天交周报" → 自动进任务表」

2. 等用户做第①个（转发文章）→ 按 ima-inbox 入库 → 回复：
   「已入库（第 1 件完成）。顺手试试第②个？把任意群聊记录粘贴给我」
3. 用户做第②个 → 按 group-chat-digest 出纯摘要 → 回复摘要并附：
   「摘要已出（第 2 件完成）。这些要点如果要落成任务，跟我说"做成任务"就行」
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

7. 【最后动作，且必须是最后动作】MEMORY.md 追加一行：onboarding_completed: true
   追加后自检：grep MEMORY.md 确认该行存在 → 此刻流程才算真正结束。
   若追加前对话就中断：下次对话开头（MEMORY.md 无此行）必须补发速查卡并引导用户做 3 件事。
```

## STEP 8 离场续接（跨会话门禁，防"交卷失败"）

```
1. 任何对话开始时，若 MEMORY.md 存在本套件配置（tencent_smartsheet/ima 段）但无 onboarding_completed: true
   → 说明上次搭建完成了但没交付 → 本对话第一句必须输出 STEP 7 交付语（不重复搭建步骤）
2. 已有 onboarding_completed: true → 正常对话，不触发本步骤
```

**禁止**：在交付阶段输出"功能清单/说明书/步骤列表"式长文。价值感来自用户亲手做成三件事，不来自你解释得多全。
