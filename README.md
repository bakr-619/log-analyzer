# 🚀 Log File Analyzer

A modular Python script to analyze log files (`app.log`, `web.log`, `mysql.log`) and generate professional CSV reports (`<timestamp>log_report<file>.csv`). Built by **Abu Bakkar**, a Cloud Engineer with 1 year in Python/Django and 6 months in AWS, Ansible, Terraform, and Docker basics, this project showcases automation skills from hotel/finance DevOps tasks. 🌟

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
   git clone https://github.com/[bakr-619]/log-analyzer.git
   cd log-analyzer