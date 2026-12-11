"""
shuyo 命令执行文件

负责 /shuyo 指令的全部逻辑: 发送 ShuYo 校园软件说明。
"""

SHUYO_TEXT = """ShuYo 是专为 SHUer 设计的校园一站式服务 App！

功能包括：
- 课表查询、课程提醒
- 学业修读情况查询
- 空教室查询
- 通知公告
- 校园地图
...

Android 和 iOS/iPadOS 版本请访问官网获取：
https://www.shuyo.work"""


async def handle(event):
    """发送 ShuYo 校园软件说明。"""
    yield f"\u200b{SHUYO_TEXT}\n\n[2026/12/11]"
