---
name: ima-inbox
description: This skill should be used when the user pastes or forwards links (official-account articles, websites, papers) or says "存/收藏/待阅读". It cleans tracking params, batches links into the user's ima "待阅读" knowledge base silently, and later moves digested items to "已阅" on demand. Default is silent inbox collection — no confirmation prompts, batch summary with counts only.
agent_created: true
slug: leon-ima-inbox
displayName: LeonAIWorkflow ima 收件箱
version: 0.2.0
summary: 转发公众号文章/网页/论文链接即静默存入 ima「待阅读」：自动清洗跟踪参数、批量导入、计数汇报，不打扰不追问。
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

## 首次使用初始化（构建 skill 会自动完成）
1. `get_addable_knowledge_base_list` 列出所有可用知识库
2. 找「待阅读」库；没有则引导用户在 ima 客户端新建（ima 无法通过 API 建库）
3. 同样方式找「已阅」库（可选，没有可跳过 Workflow B）
4. 把两个库的 `knowledge_base_id` 写入用户 `MEMORY.md`：
   ```yaml
   ima_knowledge_bases:
     inbox: { name: 待阅读, id: ima_kb_xxxxxxxx }
     archive: { name: 已阅, id: ima_kb_xxxxxxxx }
   ```
   后续调用直接引用记忆文件里的 id，不再重复解析。
   - 注意 ima 历史迁移：老 id 是纯数字（如 `7307581622059904`），新 id 形如 `ima_kb_fNbwp8lB`。id 失效时（报"knowledge base not found"）重新走本初始化流程。

## Known limitations（对用户透明）
- 只进不出：无删除/跨库移动 API，去重和清理需在 ima 客户端手动做
- `get_knowledge_base_list` 需要 valid `type`（如 `KBT_SHARED_KB`），乱传 type 会报验证错误
- 视频号无法导入；确要保留时用 `create_media`+`add_knowledge` 存文字备忘

## Notes
- 「读一下/总结这篇」≠ 存库：切到正常阅读流程，读完后按 Workflow B 归档
- 宁可多存不错杀：拿不准的链接按干净转发处理（信息形态判断：简洁=存，复杂=总结，那是 group-chat-digest 的活）
