"""
shuvpn 命令执行文件

负责 /shuvpn 指令的全部逻辑: 发送 ShuVPN 校园 VPN 软件说明。
"""

SHUVPN_TEXT = """ShuVPN 是专为 SHUer 设计的一站式校园 VPN 服务软件！

功能包括：
- 校园账户账密 / 企业微信登录
- 支持 aTrust、EasyConnect、OpenVPN 多种协议
- 提供 HTTP 代理、SOCKS5 代理、Android VPN 服务等多种接入方式

各平台安装包请访问 GitHub Releases 获取：
https://github.com/shuosc/ShuVPN/releases

支持 Android；Windows 版本正在测试中。

HarmonyOS 5.0 及更新版本适配中；HarmonyOS 4.X 及以前版本可使用 Android 安装包。"""


async def handle(event):
    """发送 ShuVPN 软件说明。"""
    yield f"\u200b{SHUVPN_TEXT}\n\n[2026/9/5]"
