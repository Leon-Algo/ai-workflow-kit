#!/usr/bin/env python3
"""SkillHub 发布准备：从 skills/ 源同步到 publish/，自动补 SkillHub frontmatter。"""
import io, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SPECS = {
    'one-click-builder': {
        'slug': 'leon-ai-workflow-builder', 'displayName': 'LeonAIWorkflow 一键构建', 'version': '0.3.3',
        'summary': '一句话搭建个人 AI Native 工作流：AI 主动弹出微信绑定与飞书/ima 授权（用户只扫码）；自动复制官方任务表模板（含自动化流）、装配三件套、生成记忆文件。',
    },
    'group-chat-digest': {
        'slug': 'leon-group-chat-digest', 'displayName': 'LeonAIWorkflow 群聊总结', 'version': '0.3.2',
        'summary': '转发群聊记录即触发：极简干货摘要 + 行动项自动进飞书任务表 + 群内链接自动存入 ima 知识库。',
    },
    'ima-inbox': {
        'slug': 'leon-ima-inbox', 'displayName': 'LeonAIWorkflow ima 收件箱', 'version': '0.3.2',
        'summary': '转发公众号文章/网页/论文链接即静默存入 ima「待阅读」：自动清洗跟踪参数、批量导入、计数汇报。',
    },
    'feishu-bitable-tasks': {
        'slug': 'leon-feishu-bitable-tasks', 'displayName': 'LeonAIWorkflow 飞书任务表', 'version': '0.3.2',
        'summary': '飞书多维表格作为个人任务唯一事实源：AI 只填标题和描述，支持创建/查询/巡检/状态流转。',
    },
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
