#!/usr/bin/env python3
"""SkillHub 发布准备：从 skills/ 源同步到 publish/，自动补 SkillHub frontmatter。"""
import io, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SPECS = {
    "one-click-builder": {
        "slug": "leon-ai-workflow-builder",
        "displayName": "LeonAIWorkflow 一键构建·个人AI工作流（微信助理+任务表+ima知识库）",
        "version": "0.8.0",
        "summary": "一句话搭建个人 AI 工作流 / AI native 工作流：自动绑定微信助理（微信里派活）、连接腾讯文档与 ima、自动创建腾讯文档智能表格工作区（任务表+灵感收集+习惯打卡+学习成长+驾驶舱，1:1 复刻）、装配群聊总结/知识库沉淀/任务管理等技能、生成 AI 记忆文件。用户只需微信扫码。触发场景与搜索词（满足其一即用）：LeonAIWorkflow、搭建 AI 工作流、搭建个人工作流、一键搭建 AI native 工作流、微信助理怎么绑、微信里给 AI 派活、群聊自动总结、文章自动存知识库、任务自动进表格、个人任务管理系统、ima 知识库初始化、腾讯文档智能表格、智能体工作流搭建、帮我建一个 AI 工作流、zero-touch workflow setup。"
    },
    "group-chat-digest": {
        "slug": "leon-group-chat-digest",
        "displayName": "LeonAIWorkflow 群聊总结·微信群聊记录提炼+行动项进腾讯文档任务表",
        "version": "0.4.1",
        "summary": "转发群聊记录即触发：极简干货摘要（像群友转述、不注水）+ 行动项自动进腾讯文档智能表格任务表 + 群内文章链接自动存入 ima 知识库。触发场景与搜索词（满足其一即用）：群聊总结、群总结、聊天记录总结、聊天记录提炼、群消息分析、群聊复盘、提取群聊要点、群里聊了什么、会议纪要、行动项提取、待办自动进表格、群里的链接保存、微信群聊天记录导出总结、group chat summary。"
    },
    "ima-inbox": {
        "slug": "leon-ima-inbox",
        "displayName": "LeonAIWorkflow ima收件箱·文章链接静默存入ima知识库待阅读",
        "version": "0.4.0",
        "summary": "转发公众号文章/网页/论文链接即静默存入 ima 知识库「待阅读」文件夹：自动清洗跟踪参数、批量导入、计数汇报、不打扰。自动初始化 ima 知识库结构（默认个人库+文件夹）。触发场景与搜索词（满足其一即用）：ima、ima 知识库、待阅读、稍后读、read it later、文章收藏、微信文章保存、公众号文章存档、知识库沉淀、链接存入知识库、把这篇文章存起来、帮我收藏这篇文章。"
    },
    "feishu-bitable-tasks": {
        "slug": "leon-feishu-bitable-tasks",
        "displayName": "LeonAIWorkflow 飞书任务表·个人任务管理多维表格（已弃用，用腾讯文档版）",
        "version": "0.5.0",
        "summary": "⚠️ 已弃用：LeonAIWorkflow v2.1 起任务后端统一为腾讯文档智能表格（leon-tencent-smartsheet-tasks），本 skill 仅供存量飞书用户维护旧表使用。触发场景与搜索词：飞书多维表格、bitable task management、飞书任务表（仅存量用户搜索时兜底命中）。"
    },
    "tencent-smartsheet-tasks": {
        "slug": "leon-tencent-smartsheet-tasks",
        "displayName": "LeonAIWorkflow 腾讯文档任务表·智能表格个人任务管理",
        "version": "0.2.0",
        "summary": "腾讯文档智能表格作为个人任务唯一事实源（v2.1 唯一路径，微信扫码授权）：AI 填标题并自动分类任务标签/清单，写入后强制回读校验。支持创建/查询/每日日报（助理生成+微信推送）/状态流转。工作区含任务表+灵感收集+习惯打卡+学习成长+驾驶舱。触发场景与搜索词（满足其一即用）：腾讯文档、智能表格、任务管理、个人任务看板、todo、待办、四象限、加个任务、查任务、任务表、微信扫码授权、smartsheet task management。"
    }
}

ok = True
for name, meta in SPECS.items():
    src = os.path.join(ROOT, 'skills', name, 'SKILL.md')
    dst_dir = os.path.join(ROOT, 'publish', f'leon-{name}' if name != 'one-click-builder' else 'leon-ai-workflow-builder')
    dst = os.path.join(dst_dir, 'SKILL.md')
    if not os.path.exists(src):
        print(f'FAIL {name}: source missing'); ok = False; continue
    t = io.open(src, encoding='utf-8').read()
    m = re.match(r'^---\n(.*?)\n---\n', t, re.S)
    if not m:
        print(f'FAIL {name}: bad frontmatter'); ok = False; continue
    fm, body = m.group(1), t[m.end():]
    # 补/改 SkillHub 字段（name/description/agent_created 保留原值）
    for key, val in meta.items():
        if re.search(rf'^{key}:', fm, re.M):
            fm = re.sub(rf'^{key}:.*$', f'{key}: {val}', fm, flags=re.M)
        else:
            fm += f'\n{key}: {val}'
    if not re.search(r'^license:', fm, re.M):
        fm += '\nlicense: MIT'
    out = '---\n' + fm + '\n---\n' + body
    # 校验 frontmatter 闭合
    if not out.startswith('---\n') or '---\n' not in out[4:]:
        print(f'FAIL {name}: unclosed frontmatter'); ok = False; continue
    os.makedirs(dst_dir, exist_ok=True)
    io.open(dst, 'w', encoding='utf-8').write(out)
    print(f'OK {name} -> {dst} (v{meta["version"]})')

sys.exit(0 if ok else 1)


# ---- plugins/ 镜像同步（消灭手动维护的副本）----
import shutil
PLUGIN_MAP = {
    'one-click-builder': 'one-click-builder',
    'group-chat-digest': 'group-chat-digest',
    'ima-inbox': 'ima-inbox',
    'feishu-bitable-tasks': 'feishu-bitable-tasks',
    'tencent-smartsheet-tasks': 'tencent-smartsheet-tasks',
}
for src_name, dst_name in PLUGIN_MAP.items():
    src = os.path.join(ROOT, 'skills', src_name, 'SKILL.md')
    dst_dir = os.path.join(ROOT, 'plugins', dst_name)
    os.makedirs(dst_dir, exist_ok=True)
    dst = os.path.join(dst_dir, 'SKILL.md')
    if os.path.exists(src):
        shutil.copy2(src, dst)
        print(f'PLUGIN-SYNC {src_name} -> plugins/{dst_name}/SKILL.md')
    else:
        print(f'WARN {src_name}: skills source missing')
