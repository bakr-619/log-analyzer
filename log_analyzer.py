import os
import csv
import datetime
from typing import Dict, List

def read_log_file(file_path: str) -> List[str]:
    """Read the log file and return lines as a list."""
    try:
        with open(file_path, 'r') as file:
            return file.readlines()
    except FileNotFoundError:
        print(f"Error: File {file_path} not found.")
        return []
    except Exception as e:
        print(f"Error reading file {file_path}: {e}")
        return []

def analyze_log(lines: List[str]) -> Dict[str, any]:
    """Analyze log lines to count total and error lines, collect errors."""
    total_lines = len(lines)
    error_lines = 0
    errors = []

    for line in lines:
        if "ERROR" in line.upper() or "error" in line.lower():
            error_lines += 1
            errors.append(line.strip())

    return {
        "number_of_lines": total_lines,
        "error_lines": error_lines,
        "errors": errors
    }

def generate_report(file_name: str, analysis: Dict[str, any]) -> str:
    """Generate a CSV report file name with timestamp."""
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    report_file = f"{timestamp}log_report{file_name.split('.')[0]}.csv"
    return os.path.join("log_report", report_file)

def write_csv_report(file_path: str, analysis: Dict[str, any]) -> None:
    """Write analysis results to a CSV file."""
    with open(file_path, 'w', newline='') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["access_time", "number_of_lines", "error_lines", "errors"])
        access_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        writer.writerow([
            access_time,
            analysis["number_of_lines"],
            analysis["error_lines"],
            "\n".join(analysis["errors"]) if analysis["errors"] else "No errors"
        ])
    print(f"Report generated: {file_path}")

def main():
    """Main function to run the log analyzer."""
    import sys
    if len(sys.argv) != 2:
        print("Usage: python log_analyzer.py <log_file>")
        sys.exit(1)

    log_file = sys.argv[1]
    if not log_file.endswith(('.log')):
        print("Error: Please provide a .log file.")
        sys.exit(1)

    os.makedirs("log_report", exist_ok=True)
    lines = read_log_file(log_file)
    if lines:
        analysis = analyze_log(lines)
        report_path = generate_report(log_file, analysis)
        write_csv_report(report_path, analysis)

if __name__ == "__main__":
    main()