# 🚀 Log File Analyzer
![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg) 
![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)

A modular Python script to analyze log files (`app.log`, `web.log`, `mysql.log`) and generate professional CSV reports (`<timestamp>log_report<file>.csv`). Built by **Abu Bakkar**

## 🎯 Features
- Analyzes log files for total lines and error lines (marked by "ERROR" or "error").
- Generates CSV reports with `access_time`, `number_of_lines`, `error_lines`, and `errors`.
- Modular design with error handling for robustness.

## 🛠️ Setup Guide
### Prerequisites
- Python 3.x
- pip (optional for virtualenv)

### Installation
1. Clone repo:
   ```bash
   git clone [https://github.com/](https://github.com/)[bakr-619]/log-analyzer.git
   cd log-analyzer
