# WannaCry Detector Lite

[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue)](https://python.org)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![Tests](https://img.shields.io/badge/tests-117%20passed-brightgreen)]()
[![Coverage](https://img.shields.io/badge/coverage-85%25-brightgreen)]()

**Công cụ phát hiện mã độc WannaCry dành cho nghiên cứu học thuật.**
*A lightweight WannaCry ransomware detection tool for academic research.*

---

## Tổng quan | Overview

`wannacry-detector-lite` là dự án nghiên cứu được phát triển bởi **PTIT Security Research Lab**, sử dụng kiến trúc phát hiện 3 lớp (ML + PE Analysis + YARA) để phát hiện các biến thể của mã độc WannaCry.

### 3 Lớp phát hiện | 3 Detection Layers

| Lớp | Mô tả | Công nghệ |
|-----|-------|-----------|
| **ML Engine** | Random Forest 16 đặc trưng PE/entropy/byte-distribution | scikit-learn |
| **PE Analyzer** | Kiểm tra cấu trúc PE, packer, suspicious imports | pefile |
| **YARA Engine** | Rules WannaCry (mutex, killswitch domain, strings) | yara-python |

### Những gì KHÔNG có | What is NOT included

- Không gọi API VirusTotal / MalwareBazaar / ThreatFox / AlienVault OTX
- Không có Honeypot / Decoy files
- Không real-time Monitor / Watchdog
- Không Network / Process Monitor
- Không chứa mẫu mã độc thật trong repository

---

## Cài đặt | Installation

### Yêu cầu | Requirements
- Python 3.10+
- Windows 10/11 hoặc Linux
- yara-python yêu cầu build tools trên Linux (`apt install libyara-dev`)

```bash
# Clone repository
git clone <repo-url>
cd wannacry-detector-lite

# Cài đặt dependencies
pip install -r requirements.txt

# (Tuỳ chọn) Cài dev dependencies
pip install -r requirements-dev.txt
```

---

## Sử dụng nhanh | Quick Start

### CLI — Quét file/thư mục

```bash
# Tạo dataset huấn luyện (synthetic)
python scripts/build_wannacry_dataset.py

# Huấn luyện mô hình
python train_model.py

# Quét một thư mục
python main.py --scan /path/to/target --verbose

# Quét và xuất báo cáo
python main.py --scan /path/to/target --report-format json,csv

# Dùng file config tuỳ chỉnh
python main.py --scan /path/to/target --config custom_config.json
```

### GUI

```bash
# Mở giao diện đồ hoạ
python main.py --gui
```

Giao diện gồm 3 tab:
- **Dashboard**: Trạng thái các engine + tóm tắt lần quét gần nhất
- **Scan**: Chọn thư mục, chạy quét, xem kết quả, xuất báo cáo
- **Training**: Tạo dataset + huấn luyện mô hình Random Forest

---

## Training Workflow

```bash
# Bước 1: Tạo dataset
python scripts/build_wannacry_dataset.py \
    --wannacry-count 500 \
    --benign-count 2000 \
    --output datasets/wannacry_lite.csv

# Bước 2: Huấn luyện
python train_model.py \
    --dataset datasets/wannacry_lite.csv \
    --n-estimators 200 \
    --max-depth 20

# Bước 3: Kiểm tra
python main.py --scan tests/fixtures/
```

---

## Cấu trúc dự án | Project Structure

```
wannacry-detector-lite/
├── main.py                 # CLI entrypoint + GUI launcher
├── train_model.py          # Random Forest training
├── core/                   # Detection modules
│   ├── feature_extractor.py  # 16 PE/entropy features
│   ├── ml_engine.py        # ML model loader + predictor
│   ├── pe_analyzer.py      # PE structure analysis
│   ├── yara_engine.py      # YARA rule engine wrapper
│   ├── scanner.py          # 3-layer detection pipeline
│   ├── fp_reducer.py       # Hash/path whitelist
│   ├── config_manager.py   # JSON config + validation
│   ├── logger_setup.py     # Centralized logging
│   ├── report_generator.py # CSV + JSON reports
│   └── pdf_reporter.py     # PDF reports (optional)
├── gui/                    # CustomTkinter GUI
├── rules/wannacry.yar      # YARA rules (WannaCry-only)
├── scripts/                 # Dataset builder
├── tests/                   # Test suite (85% coverage)
└── docs/                    # Documentation
```

---

## Chạy Tests | Running Tests

```bash
# Chạy toàn bộ test suite
pytest

# Kèm coverage report
pytest --cov=core --cov-report=term-missing

# Kiểm tra code style
ruff check .

# Type checking
pyright
```

---

## Cảnh báo học thuật | Academic Disclaimer

> **CẢNH BÁO: Công cụ này chỉ dành cho mục đích NGHIÊN CỨU HỌC THUẬT.**
> - Chỉ sử dụng trên hệ thống bạn sở hữu hoặc có quyền phân tích rõ ràng.
> - Không sử dụng để phát tán hoặc thực thi mã độc dưới bất kỳ hình thức nào.
> - Tác giả không chịu trách nhiệm về việc sử dụng sai mục đích hoặc thiệt hại phát sinh.
>
> **WARNING: This tool is for ACADEMIC RESEARCH PURPOSES ONLY.**
> - Only use on systems you own or have explicit permission to analyze.
> - Do not use to distribute or execute malware in any form.
> - The authors assume no liability for misuse or damages.

---

## Tài liệu tham khảo | References

- [MITRE ATT&CK — S0366 WannaCry](https://attack.mitre.org/software/S0366/)
- [CISA Alert TA17-132A](https://www.cisa.gov/uscert/ncas/alerts/TA17-132A)
- [Microsoft WannaCrypt Analysis](https://www.microsoft.com/security/blog/2017/05/12/wannacrypt-ransomware-worm-targets-out-of-date-systems/)

## Giấy phép | License

MIT License — Xem file [LICENSE](LICENSE)
# WannyCry-MMHCS
