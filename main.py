import flet as ft
import threading
import sys
import os
import importlib.util
import time

# 重定向标准输出到 Flet UI
class OutputRedirector:
    def __init__(self, log_view):
        self.log_view = log_view
        self.buffer = ""

    def write(self, text):
        self.buffer += text
        if "\n" in self.buffer:
            lines = self.buffer.split("\n")
            for line in lines[:-1]:
                if line.strip():
                    self.log_view.controls.append(ft.Text(line, size=12, font_family="monospace"))
            self.buffer = lines[-1]
            self.log_view.update()
            self.log_view.scroll_to(offset=-1, duration=100)

    def flush(self):
        pass

def main(page: ft.Page):
    page.title = "GongCheng Auto (Flet Remote)"
    page.theme_mode = ft.ThemeMode.DARK
    page.padding = 20

    # 状态变量
    running = False

    # UI 控件
    log_view = ft.Column(scroll=ft.ScrollMode.ALWAYS, expand=True)
    server_url = ft.TextField(label="OCR Server URL", value="http://192.168.1.100:5000/ocr", expand=True)
    device_uri = ft.TextField(label="Airtest Device URI", value="android://127.0.0.1:5555/", expand=True)

    start_btn = ft.ElevatedButton(
        "Start Script",
        icon=ft.icons.PLAY_ARROW,
        bgcolor=ft.colors.GREEN_700,
        color=ft.colors.WHITE,
        on_click=lambda _: start_logic()
    )

    stop_btn = ft.ElevatedButton(
        "Exit App",
        icon=ft.icons.STOP,
        bgcolor=ft.colors.RED_700,
        color=ft.colors.WHITE,
        on_click=lambda _: sys.exit(0)
    )

    # 日志重定向
    sys.stdout = OutputRedirector(log_view)
    sys.stderr = sys.stdout

    def run_gc_thread():
        nonlocal running
        try:
            # 设置环境变量
            os.environ["OCR_SERVER_URL"] = server_url.value
            os.environ["AIRTEST_DEVICE_URI"] = device_uri.value

            print(f"Connecting to: {device_uri.value}")
            from airtest.core.api import auto_setup
            auto_setup(__file__, logdir=False, devices=[device_uri.value])

            # 动态加载核心脚本
            script_path = os.path.join(os.path.dirname(__file__), "gongcheng.py")
            spec = importlib.util.spec_from_file_location("gongcheng_script", script_path)
            gc_module = importlib.util.module_from_spec(spec)
            sys.modules["gongcheng_script"] = gc_module
            spec.loader.exec_module(gc_module)

            print("Starting attack_loop...")
            if hasattr(gc_module, 'attack_loop'):
                gc_module.attack_loop(gc_module.MY_KINGDOM)
            else:
                print("Error: attack_loop not found in gongcheng.py")

        except Exception as e:
            print(f"Crash: {str(e)}")
        finally:
            running = False
            start_btn.disabled = False
            page.update()

    def start_logic():
        nonlocal running
        if not running:
            running = True
            start_btn.disabled = True
            page.update()
            threading.Thread(target=run_gc_thread, daemon=True).start()

    # 页面布局
    page.add(
        ft.Text("GongCheng Automation", size=24, weight=ft.FontWeight.BOLD),
        ft.Row([server_url]),
        ft.Row([device_uri]),
        ft.Container(
            content=log_view,
            border=ft.border.all(1, ft.colors.OUTLINE),
            border_radius=10,
            padding=10,
            expand=True,
            bgcolor=ft.colors.BLACK12
        ),
        ft.Row([start_btn, stop_btn], alignment=ft.MainAxisAlignment.CENTER)
    )

if __name__ == "__main__":
    ft.app(target=main)
