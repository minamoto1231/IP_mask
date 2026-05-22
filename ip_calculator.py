"""
网络和IP地址计算器 - 桌面版
使用 pywebview 创建原生 Windows 窗口加载 index.html
"""
import os
import sys
import webview


def resource_path(relative_path):
    """获取打包后资源文件的路径（兼容 PyInstaller）"""
    try:
        base_path = sys._MEIPASS
    except AttributeError:
        base_path = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base_path, relative_path)


if __name__ == '__main__':
    html_path = resource_path('index.html')

    # 必须先创建窗口，再调用 start()
    webview.create_window(
        title='网络和IP地址计算器',
        url=html_path,
        width=1080,
        height=800,
        min_size=(720, 540),
        resizable=True,
        text_select=True,
    )

    # 优先使用 edgechromium（需 WebView2 运行时）
    # 若失败则自动降级至 mshtml（IE 内核，无需额外运行时）
    try:
        webview.start(gui='edgechromium')
    except Exception:
        webview.start(gui='mshtml')
