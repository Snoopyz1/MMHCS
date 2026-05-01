"""WannaCry Detector Lite — Giao diện chính."""

import sys
from pathlib import Path

import customtkinter as ctk

from gui.dashboard_tab import DashboardTab
from gui.scan_tab import ScanTab
from gui.training_tab import TrainingTab


def launch_gui() -> None:
    """Khởi động giao diện CustomTkinter."""
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("dark-blue")

    app = WannaCryApp()
    app.mainloop()


class WannaCryApp(ctk.CTk):
    """Cửa sổ chính với giao diện tab."""

    def __init__(self) -> None:
        super().__init__()

        self.title("WannaCry Detector Lite v1.0")
        self.geometry("900x650")
        self.minsize(700, 500)

        icon_path = Path("assets/icon.ico")
        if icon_path.exists():
            try:
                self.iconbitmap(str(icon_path))
            except Exception:
                pass

        self._build_ui()
        self.protocol("WM_DELETE_WINDOW", self._on_close)

    def _build_ui(self) -> None:
        """Xây dựng giao diện tab."""
        self.tab_view = ctk.CTkTabview(self)
        self.tab_view.pack(fill="both", expand=True, padx=10, pady=10)

        self.tab_view.add("Bảng Điều Khiển")
        self.tab_view.add("Quét File")
        self.tab_view.add("Huấn Luyện")

        dashboard_frame = self.tab_view.tab("Bảng Điều Khiển")
        scan_frame = self.tab_view.tab("Quét File")
        training_frame = self.tab_view.tab("Huấn Luyện")

        self.dashboard_tab = DashboardTab(dashboard_frame)
        self.dashboard_tab.pack(fill="both", expand=True)

        self.scan_tab = ScanTab(scan_frame)
        self.scan_tab.pack(fill="both", expand=True)
        self.scan_tab._on_scan_complete = self.dashboard_tab.update_summary

        self.training_tab = TrainingTab(training_frame)
        self.training_tab.pack(fill="both", expand=True)

        self._check_engine_status()

        self.status_bar = ctk.CTkLabel(
            self,
            text="Sẵn sàng | Công cụ nghiên cứu học thuật — sử dụng có trách nhiệm",
            anchor="w",
            font=ctk.CTkFont(size=11),
            text_color="gray",
        )
        self.status_bar.pack(fill="x", padx=10, pady=(0, 5))

    def _on_close(self) -> None:
        """Đóng cửa sổ."""
        self.destroy()
        sys.exit(0)

    def _check_engine_status(self) -> None:
        """Kiểm tra trạng thái ML và YARA khi khởi động."""
        model_path = Path("models/wannacry_rf.pkl")
        self.dashboard_tab.update_ml_status(model_path.exists())

        rules_path = Path("rules/wannacry.yar")
        if rules_path.exists():
            try:
                import yara
                rules = yara.compile(filepath=str(rules_path))
                count = 0
                for _ in rules:
                    count += 1
                self.dashboard_tab.update_yara_status(True, count)
            except Exception:
                self.dashboard_tab.update_yara_status(False)
        else:
            self.dashboard_tab.update_yara_status(False)
