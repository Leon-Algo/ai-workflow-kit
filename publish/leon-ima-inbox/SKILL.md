---
name: ima-inbox
description: This skill should be used when the user pastes or forwards links (official-account articles, websites, papers) or says "存/收藏/待阅读". It cleans tracking params, batches links into the user's ima "待阅读" knowledge base silently, and later moves digested items to "已阅" on demand. Default is silent inbox collection — no confirmation prompts, batch summary with counts only.
agent_created: true
version: 0.4.1
slug: leon-ima-inbox
displayName: LeonAIWorkflow ima收件箱·文章链接静默存入ima知识库待阅读
summary: 转发公众号文章/网页/论文链接即静默存入 ima 知识库「待阅读」文件夹：自动清洗跟踪参数、批量导入、计数汇报、不打扰。自动初始化 ima 知识库结构（默认个人库+文件夹）。触发场景与搜索词（满足其一即用）：ima、ima 知识库、待阅读、稍后读、read it later、文章收藏、微信文章保存、公众号文章存档、知识库沉淀、链接存入知识库、把这篇文章存起来、帮我收藏这篇文章。
license: MIT
---

# 链接 → ima「待阅读」静默收件箱

## Overview
用户转发单条干净链接 = 默认意图"存起来以后读"。**默认静默收件，不追问、不确认、不打扰**；批量操作后只报一句计数。这是"延迟阅读"工作流：转发即收，攒着，定期读+归档。

## Workflow A — 单链接/批量链接暂存
1. **清洗 URL**（决定去重与稳定打开，必须做）：
   - 剥掉跟踪参数：`scene` `click_id` `srcid` `sharer_shareinfo*` `mpshare` `shareRedId` `track_code` `apptime` `share_id` `share_channel` `xhsshare` `author_share` `ignoreEngage` `app_platform` `app_version` `share_from_user_hidden`
   - 保留核心参数：公众号 `__biz`/`mid`/`idx`/`sn`/`chksm`；**小红书必须保留 `xsec_token`**（否则页面打不开）
2. **过滤不可入库项**：视频号（`weixin.qq.com/sph/...`，无直链）、截断断链、纯图片/表情/语音 → 跳过并记录原因
3. **批量导入**：`mcp__ima-mcp__import_urls`，每批 ≤10 条
   - ⚠️ 已知 bug：常规调用会把数组参数双重序列化（报 "received string; expected array"）。**稳定绕行**：先 `ToolSearch` 加载该工具，再用 `DeferExecuteTool` 调用，urls 传数组字面量
4. **报告**：极简——库名、成功条数、失败项及原因、一句主题关联提示（这条内容对应用户哪个项目）。不长篇大论。

## Workflow B — 归档已阅
用户说「归档已阅 / 清理待阅读」时：
1. `search_knowledge_base` 或 `get_knowledge_list` 列出「待阅读」近期条目
2. 对已读条目：读取 → 生成 1~2 行摘要 → `add_knowledge` 存入「已阅」库（附摘要作为备注）
3. ⚠️ ima API 无删除：原条目留在「待阅读」，**提示用户在 ima 客户端手动删除**，AI 侧认为已归档
4. 报告：本次归档 N 条 + 每条 1 行摘要 + 提醒手动清理

## 首次使用初始化（构建 skill 会自动完成，用户零操作）
1. `get_addable_knowledge_base_list` 列出所有可写入知识库
2. **优先找现成的「待阅读」库**（部分账号已有）
3. **没有 → 全自动创建，零用户操作**：每个 ima 账号自带一个默认个人知识库（列表中名称形如"昵称的知识库"的那个）。定位默认库 → 用 `create_knowledge_base_folder` 在其根目录创建文件夹「待阅读」（API 已实测可用，media_id 返回即成功）
4. 同样方式创建「已阅」文件夹（可选）
5. **结构约定**：文件夹位于默认个人库内，用 folder_id 区分收件箱/归档，不再依赖多库
6. 写入用户 `MEMORY.md`：
   ```yaml
   ima_knowledge_bases:
     default_library: { name: <默认个人库名>, id: ima_kb_xxxxxxxx }
     inbox_folder: { name: 待阅读, folder_id: folder_xxxxxxxx }
     archive_folder: { name: 已阅, folder_id: <或 null> }
     legacy_ids: { note: "旧版用独立库，迁移账号时用 get_knowledge_list 按 folder_id 过滤" }
   ```
   后续所有读/写/移操作都基于 `default_library.id + inbox_folder.folder_id` 定位。
7. ⚠️ ima 无删除/移动删除 API：清理和归档仍需用户在客户端操作（平台限制，如实告知）

## Known limitations（对用户透明）
- 只进不出：无删除/跨库移动 API，去重和清理需在 ima 客户端手动做
- `get_knowledge_base_list` 需要 valid `type`（如 `KBT_SHARED_KB`），乱传 type 会报验证错误
- 视频号无法导入；确要保留时用 `create_media`+`add_knowledge` 存文字备忘

## Notes
- 「读一下/总结这篇」≠ 存库：切到正常阅读流程，读完后按 Workflow B 归档
- 宁可多存不错杀：拿不准的链接按干净转发处理（信息形态判断：简洁=存，复杂=总结，那是 group-chat-digest 的活）
