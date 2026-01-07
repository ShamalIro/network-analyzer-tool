                                📡 Network Analyzer Tool (Python + Nmap)
                                        📌 Project Overview

The Network Analyzer Tool is an automated network monitoring solution built using Python and Nmap.
It performs daily network scans, tracks open ports and running services, compares results with previous scans, and generates security alerts when changes are detected.

This tool is designed to demonstrate network security automation, baseline comparison, and alerting mechanisms commonly used in real-world SOC and DevOps environments.

🎯 Key Features

🔍 Automated network scanning using Nmap
🧠 Detects new open ports
🔄 Detects service and version changes
🗂 Maintains historical scan records
🚨 Generates security alerts in log files
⏰ Fully automated using Windows Task Scheduler

🛠 Technologies Used
    Python 3
    Nmap
    Windows Task Scheduler
    Regular Expressions (Regex)
    File-based logging

📁 Project Structure
NETWORK ANALYZER TOOL/
│
├── scanner.py                # Main Python script
├── results/
│   ├── scan_YYYY-MM-DD.txt   # Daily scan reports
│   └── security_alerts.log   # Security alerts
└── README.md                 # Project documentation

⚙️ How It Works

1.The script runs an Nmap service scan (-sV) on a target host.
2.Scan output is saved as a date-based report.
3.The latest scan is compared with the previous scan.
4.The tool detects:
    New open ports
    New services
    Service/version changes
5.If changes are found, alerts are:
    Printed to the console
    Logged in security_alerts.log
6.The script runs automatically every day using Windows Task Scheduler.

Setup & Usage
    Requirements
        Python 3.10+
        Nmap installed and added to PATH
    Verify installation:        
        python --version
        nmap --version

Security Use Case
    This tool helps identify:
        Unauthorized services
        Unexpected configuration changes
        Potential attack surfaces
        Misconfigured network devices

Future Improvements  
    JSON report generation
    Email / Slack alerts
    Multi-host scanning
    OS detection
    Web dashboard      
