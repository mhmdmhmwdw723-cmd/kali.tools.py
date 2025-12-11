#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════
#    ULTIMATE ETHICAL HACKING TOOLKIT 2025 PLUS
#    Enhanced Edition with FPHA.sh
#    Includes All Classic Tools + New Additions
# ═══════════════════════════════════════════════════════════

import os
import sys
import time
import subprocess
import json
import requests
import shutil
from pathlib import Path

# تعريف ألوان بسيطة للواجهة الكلاسيكية
class Colors:
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    PURPLE = '\033[95m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    END = '\033[0m'

# اختصارات للألوان
R = Colors.RED
G = Colors.GREEN
Y = Colors.YELLOW
B = Colors.BLUE
P = Colors.PURPLE
C = Colors.CYAN
W = Colors.WHITE
E = Colors.END
BO = Colors.BOLD

# مسارات الملفات
HOME_DIR = Path.home()
SCRIPT_PATH = HOME_DIR / "ultimate_hacking_toolkit.py"
TOOLS_DIR = HOME_DIR / "hacking-tools"
CONFIG_FILE = HOME_DIR / ".ultimate-eth-config.json"

class UltimateToolManager:
    """مدير الأدوات المتكامل"""
    
    TOOLS_DATABASE = {
        "1": {
            "id": "lazyscript",
            "name": "Lazyscript",
            "desc": "All-in-one hacking tool installer",
            "repo": "https://github.com/TechnicalMujeeb/Lazyscript.git",
            "cmd": "bash lazyscript.sh"
        },
        "2": {
            "id": "metasploit-termux",
            "name": "Metasploit Termux",
            "desc": "Metasploit Framework installer",
            "repo": "https://github.com/gushmazuko/metasploit_in_termux.git",
            "cmd": "bash metasploit.sh"
        },
        "3": {
            "id": "zphisher",
            "name": "Zphisher",
            "desc": "Automated phishing tool",
            "repo": "https://github.com/htr-tech/zphisher.git",
            "cmd": "bash zphisher.sh"
        },
        "4": {
            "id": "hiddeneye",
            "name": "HiddenEye",
            "desc": "Modern phishing tool",
            "repo": "https://github.com/DarkSecDevelopers/HiddenEye-Reborn.git",
            "cmd": "python3 HiddenEye.py"
        },
        "5": {
            "id": "fsociety",
            "name": "FSociety",
            "desc": "Penetration testing framework",
            "repo": "https://github.com/Manisso/fsociety.git",
            "cmd": "python3 fsociety.py"
        },
        "6": {
            "id": "nmap",
            "name": "Nmap",
            "desc": "Network security scanner",
            "repo": "package",
            "cmd": "nmap"
        },
        "7": {
            "id": "sqlmap",
            "name": "SQLMap",
            "desc": "SQL injection tool",
            "repo": "package",
            "cmd": "sqlmap"
        },
        "8": {
            "id": "hydra",
            "name": "Hydra",
            "desc": "Password cracking tool",
            "repo": "package",
            "cmd": "hydra"
        },
        "9": {
            "id": "beef",
            "name": "BeEF Framework",
            "desc": "Browser exploitation",
            "repo": "https://github.com/beefproject/beef.git",
            "cmd": "ruby beef"
        },
        "10": {
            "id": "routersploit",
            "name": "RouterSploit",
            "desc": "Router exploitation",
            "repo": "https://github.com/threat9/routersploit.git",
            "cmd": "python3 rsf.py"
        },
        "11": {
            "id": "hashcat",
            "name": "Hashcat",
            "desc": "Advanced password recovery tool",
            "repo": "package",
            "cmd": "hashcat --help"
        },
        "12": {
            "id": "ngrok",
            "name": "Ngrok",
            "desc": "Secure tunnels to localhost",
            "repo": "https://github.com/ngrok/ngrok.git",
            "cmd": "./ngrok"
        },
        "13": {
            "id": "apkmod",
            "name": "APK Mod Tool",
            "desc": "APK modification and security testing",
            "repo": "https://github.com/Hax4us/Apkmod.git",
            "cmd": "python3 apkmod.py"
        },
        "14": {
            "id": "android-pin-bruteforce",
            "name": "Android PIN Bruteforce",
            "desc": "Android PIN cracking tool",
            "repo": "https://github.com/urbanadventurer/Android-PIN-Bruteforce.git",
            "cmd": "python android_pin_bruteforce.py"
        },
        "15": {
            "id": "free-proxy",
            "name": "Free Proxy",
            "desc": "Free proxy finder and checker",
            "repo": "https://github.com/mishakorzik/Free-Proxy.git",
            "cmd": "python3 Free-Proxy.py"
        },
        "16": {
            "id": "sara",
            "name": "SARA",
            "desc": "Synthetic Aperture Radar Analysis Tool",
            "repo": "https://github.com/termuxhackers-id/SARA.git",
            "cmd": "python sara.py"
        },
        "17": {
            "id": "adb-toolkit",
            "name": "ADB Toolkit",
            "desc": "Android Debug Bridge tools collection",
            "repo": "https://github.com/an0n7os/ADB-Toolkit.git",
            "cmd": "sudo bash ADB-Toolkit.sh"
        },
        "18": {
            "id": "telegram-ip-getter",
            "name": "Telegram IP Getter",
            "desc": "Get IP address from Telegram users",
            "repo": "https://github.com/n0a/telegram-get-remote-ip.git",
            "cmd": "python3 tgi.py"
        },
        "19": {
            "id": "telegram-video-ext-poc",
            "name": "Telegram Video Ext PoC",
            "desc": "Telegram video extension manipulation proof-of-concept",
            "repo": "https://github.com/0x6rss/telegram-video-extension-manipulation-PoC.git",
            "cmd": "python3 poc.py"
        },
        "20": {
            "id": "wifipumpkin3",
            "name": "WiFi Pumpkin 3",
            "desc": "Wireless security auditing tool for rogue AP attacks",
            "repo": "https://github.com/paramint/wifipumpkin3.git",
            "cmd": "python3 wifipumpkin3.py"
        },
        "21": {
            "id": "hackndroid",
            "name": "HacknDroid",
            "desc": "Android penetration testing and hacking tools collection",
            "repo": "https://github.com/RaffaDNDM/HacknDroid.git",
            "cmd": "python HacknDroid.py"
        },
        "22": {
            "id": "sn1per",
            "name": "Sn1per",
            "desc": "Automated pentesting reconnaissance scanner",
            "repo": "https://github.com/1N3/Sn1per.git",
            "cmd": "sudo sniper"
        },
        "23": {
            "id": "termux-adb-removal",
            "name": "Termux ADB Removal",
            "desc": "Remove ADB tools and clean Termux installation",
            "repo": "https://github.com/MasterDevX/Termux-ADB/raw/master/RemoveTools.sh",
            "cmd": "bash RemoveTools.sh"
        },
        "24": {
            "id": "fpha",
            "name": "FPHA.sh",
            "desc": "Facebook Phishing Attack Tool with 37+ Pages",
            "repo": "https://github.com/princekrvert/fpha.sh.git",
            "cmd": "bash fpha.sh"
        }
    }
    
    @staticmethod
    def run_cmd(command, show_output=True):
        """تنفيذ أمر في الطرفية"""
        try:
            if show_output:
                print(f"{C}[>] Executing: {command[:50]}...{E}")
                os.system(command)
                return True
            else:
                result = subprocess.run(command, shell=True, capture_output=True)
                return result.returncode == 0
        except Exception as e:
            print(f"{R}[X] Error: {e}{E}")
            return False
    
    @staticmethod
    def install_tool(tool_num):
        """تثبيت أداة محددة"""
        tool = UltimateToolManager.TOOLS_DATABASE.get(tool_num)
        if not tool:
            print(f"{R}[!] Invalid tool number{E}")
            return
        
        print(f"\n{C}{'='*50}{E}")
        print(f"{B}Installing: {tool['name']}{E}")
        print(f"{C}{'='*50}{E}\n")
        
        # إنشاء مجلد الأدوات
        TOOLS_DIR.mkdir(exist_ok=True)
        tool_dir = TOOLS_DIR / tool['id']
        
        if tool['repo'] == "package":
            # تثبيت حزمة
            print(f"{Y}[*] Installing package: {tool['name']}{E}")
            if tool['id'] == "hashcat":
                # Hashcat قد يتطلب إعداد خاص
                UltimateToolManager.run_cmd("pkg install -y hashcat")
                UltimateToolManager.run_cmd("pkg install -y hashcat-utils")
                print(f"{Y}[*] Installing OpenCL for GPU support...{E}")
                UltimateToolManager.run_cmd("pkg install -y ocl-icd")
            elif tool['id'] == "ngrok":
                # Ngrok قد يكون متوفراً كحزمة
                UltimateToolManager.run_cmd("pkg install -y ngrok 2>/dev/null || echo 'Ngrok package not found, using GitHub installation'")
            else:
                UltimateToolManager.run_cmd(f"pkg install -y {tool['id']}")
        else:
            # تثبيت من GitHub
            if tool_dir.exists():
                print(f"{Y}[*] Updating existing tool...{E}")
                if tool['id'] == "termux-adb-removal":
                    # تحميل الملف مباشرة
                    UltimateToolManager.run_cmd(f"wget -O {tool_dir}/RemoveTools.sh {tool['repo']}")
                else:
                    UltimateToolManager.run_cmd(f"cd {tool_dir} && git pull")
            else:
                print(f"{Y}[*] Cloning/downloading repository...{E}")
                if tool['id'] == "termux-adb-removal":
                    # إنشاء مجلد للأداة
                    tool_dir.mkdir(exist_ok=True)
                    # تحميل الملف مباشرة
                    UltimateToolManager.run_cmd(f"wget -O {tool_dir}/RemoveTools.sh {tool['repo']}")
                else:
                    UltimateToolManager.run_cmd(f"git clone {tool['repo']} {tool_dir}")
            
            # تثبيت المتطلبات الخاصة لكل أداة
            if tool['id'] == "fpha":
                print(f"{Y}[*] Setting up FPHA.sh - Facebook Phishing Attack Tool...{E}")
                UltimateToolManager.run_cmd(f"chmod +x {tool_dir}/*.sh")
                UltimateToolManager.run_cmd(f"chmod +x {tool_dir}/*.py 2>/dev/null")
                
                # إنشاء ملف المساعدة
                help_file = tool_dir / "HELP.txt"
                help_content = """=== FPHA.sh Help ===

Facebook Phishing Attack Tool with 37+ Pages

Description:
FPHA.sh is an advanced Facebook phishing tool that includes 37+ 
different phishing pages for maximum effectiveness. It's designed 
for educational purposes and security awareness testing.

Features:
• 37+ Different Facebook phishing pages
• Automatic victim IP tracking
• Location tracking
• User-friendly interface
• Multiple attack methods
• Auto-update feature
• Custom page creation option
• Results management system

Important Notes:
1. This tool is for EDUCATIONAL PURPOSES ONLY
2. Use only on networks you own or have explicit permission to test
3. Never use this tool for illegal activities
4. Phishing without consent is ILLEGAL
5. Always comply with local laws and regulations

Legal Disclaimer:
The developer is NOT responsible for any misuse of this tool.
Users are solely responsible for their actions.
This tool is meant for:
• Security awareness training
• Educational demonstrations
• Authorized penetration testing
• Personal security testing (on your own accounts/systems)

Requirements:
1. Linux-based system (Termux, Kali Linux, etc.)
2. Internet connection
3. Web server (Apache/Nginx)
4. Basic knowledge of networking

Installation Notes for Termux:
1. Make sure all requirements are installed
2. Grant storage permissions: termux-setup-storage
3. Some features may require additional setup

Usage:
1. Run: bash fpha.sh
2. Follow the interactive menu
3. Choose phishing page type
4. Start the attack
5. Monitor results

Available Page Types:
• Standard Facebook login
• Security check pages
• Copyright violation pages
• Account verification pages
• And many more...

How to Protect Yourself:
1. Always check URL before entering credentials
2. Enable 2FA (Two-Factor Authentication)
3. Use strong, unique passwords
4. Be cautious of suspicious links
5. Keep security software updated
"""
                with open(help_file, 'w') as f:
                    f.write(help_content)
                
                print(f"{Y}[*] Installing required dependencies for FPHA.sh...{E}")
                UltimateToolManager.run_cmd("pkg install -y git php curl wget")
                UltimateToolManager.run_cmd("pkg install -y apache2 2>/dev/null || pkg install -y nginx 2>/dev/null")
                print(f"{Y}[*] Setting up web server environment...{E}")
                
            elif tool['id'] == "ngrok":
                print(f"{Y}[*] Setting up Ngrok...{E}")
                # تنزيل ثنائي Ngrok للأندرويد
                ngrok_bin_url = "https://bin.equinox.io/c/bNyj1mQVY4c/ngrok-v3-stable-linux-arm64.tgz"
                UltimateToolManager.run_cmd(f"cd {tool_dir} && wget {ngrok_bin_url} -O ngrok.tgz")
                UltimateToolManager.run_cmd(f"cd {tool_dir} && tar -xzf ngrok.tgz")
                UltimateToolManager.run_cmd(f"chmod +x {tool_dir}/ngrok")
            elif tool['id'] == "adb-toolkit":
                print(f"{Y}[*] Setting up ADB Toolkit...{E}")
                # تثبيت ADB إذا لم يكن مثبتاً
                UltimateToolManager.run_cmd("pkg install -y android-tools")
                # منح صلاحيات التنفيذ
                UltimateToolManager.run_cmd(f"chmod +x {tool_dir}/*.py")
            elif tool['id'] == "telegram-ip-getter":
                print(f"{Y}[*] Setting up Telegram IP Getter...{E}")
                # البحث عن الملف التنفيذي الرئيسي
                tgi_files = list(tool_dir.glob("*.py"))
                if tgi_files:
                    main_file = tgi_files[0]
                    UltimateToolManager.run_cmd(f"chmod +x {main_file}")
                # تثبيت المتطلبات الخاصة بـ Telegram API
                print(f"{Y}[*] Installing Telegram API requirements...{E}")
                UltimateToolManager.run_cmd("pkg install -y python python-pip")
                UltimateToolManager.run_cmd("pip install telethon requests colorama")
                # إنشاء ملف المساعدة
                help_file = tool_dir / "HELP.txt"
                help_content = """=== Telegram IP Getter Help ===

Features:
• Get IP address from Telegram users via voice calls
• Supports multiple Telegram accounts
• Save results to file
• User-friendly interface

Requirements:
1. Telegram API credentials (api_id and api_hash)
2. Active Telegram account
3. Phone number verification

How to get API credentials:
1. Go to https://my.telegram.org
2. Log in with your Telegram account
3. Go to "API development tools"
4. Create a new application
5. Copy api_id and api_hash

Usage:
1. Run: python3 tgi.py
2. Enter your phone number
3. Enter verification code
4. Enter target username or phone number
5. Start voice call to get IP

Note: This tool is for educational purposes only.
Always get proper authorization before testing.
"""
                with open(help_file, 'w') as f:
                    f.write(help_content)
            elif tool['id'] == "telegram-video-ext-poc":
                print(f"{Y}[*] Setting up Telegram Video Extension PoC...{E}")
                UltimateToolManager.run_cmd(f"chmod +x {tool_dir}/*.py")
                # إنشاء ملف المساعدة
                help_file = tool_dir / "HELP.txt"
                help_content = """=== Telegram Video Extension PoC Help ===

Proof of Concept: Video Extension Manipulation Vulnerability

Description:
This tool demonstrates how video file extensions can be manipulated 
in Telegram to potentially bypass security checks.

Features:
• Modify video file extensions
• Test file upload vulnerabilities
• Analyze Telegram's file handling

Important Notes:
1. This is a Proof-of-Concept (PoC) for educational purposes only
2. Never use this tool for malicious purposes
3. Always have proper authorization before testing
4. Respect privacy and legal boundaries

Usage:
1. Run: python3 poc.py
2. Follow the interactive menu
3. Select video file to manipulate
4. Choose target extension

Legal Disclaimer:
The developer is not responsible for any misuse of this tool.
Use only for authorized security testing and education.
"""
                with open(help_file, 'w') as f:
                    f.write(help_content)
                print(f"{Y}[*] Installing required dependencies...{E}")
                UltimateToolManager.run_cmd(f"cd {tool_dir} && pip install -r requirements.txt")
            elif tool['id'] == "wifipumpkin3":
                print(f"{Y}[*] Setting up WiFi Pumpkin 3...{E}")
                UltimateToolManager.run_cmd(f"chmod +x {tool_dir}/*.py")
                # إنشاء ملف المساعدة
                help_file = tool_dir / "HELP.txt"
                help_content = """=== WiFi Pumpkin 3 Help ===

Wireless Security Auditing Tool for Rogue AP Attacks

Description:
WiFi Pumpkin 3 is a powerful framework for rogue access point attacks,
allowing security professionals to audit WiFi networks.

Features:
• Create rogue access points (Evil Twin)
• Captive portal for credential harvesting
• DNS spoofing and phishing attacks
• Deauthentication attacks
• Network traffic monitoring
• SSL stripping capabilities

Requirements:
1. Wireless adapter supporting monitor mode
2. Root access recommended
3. Python 3.x with required dependencies

Important Notes:
1. Use only on networks you own or have explicit permission to test
2. This tool is for educational and authorized security testing only
3. Unauthorized use may be illegal
4. Always comply with local laws and regulations

Installation Notes for Termux:
1. Some features may require additional setup
2. Monitor mode might need external wireless adapter
3. Run setup script for dependencies

Usage:
1. Run: python3 wifipumpkin3.py
2. Select attack mode from menu
3. Configure target network settings
4. Start attack and monitor results

Legal Disclaimer:
The user is solely responsible for any misuse of this tool.
Always obtain proper authorization before testing any network.
"""
                with open(help_file, 'w') as f:
                    f.write(help_content)
                print(f"{Y}[*] Installing required dependencies...{E}")
                UltimateToolManager.run_cmd(f"cd {tool_dir} && pip install -r requirements.txt")
                print(f"{Y}[*] Installing system dependencies...{E}")
                UltimateToolManager.run_cmd("pkg install -y root-repo")
                UltimateToolManager.run_cmd("pkg install -y git python python-pip")
                UltimateToolManager.run_cmd("pkg install -y libffi openssl")
                print(f"{Y}[*] Setting up WiFi tools...{E}")
                UltimateToolManager.run_cmd("pkg install -y net-tools wireless-tools")
                UltimateToolManager.run_cmd("pip install scapy")
            elif tool['id'] == "hackndroid":
                print(f"{Y}[*] Setting up HacknDroid...{E}")
                UltimateToolManager.run_cmd(f"chmod +x {tool_dir}/*.py")
                # إنشاء ملف المساعدة
                help_file = tool_dir / "HELP.txt"
                help_content = """=== HacknDroid Help ===

Android Penetration Testing and Hacking Tools Collection

Description:
HacknDroid is a comprehensive collection of Android penetration testing tools,
designed for security professionals and ethical hackers to test Android security.

Features:
• Android vulnerability scanning
• APK analysis and decompilation
• Network security testing for Android
• Android device information gathering
• Security assessment tools
• Exploitation framework for Android

Requirements:
1. Termux with Python 3.x
2. ADB (Android Debug Bridge)
3. Root access (for some features)
4. Android device or emulator

Important Notes:
1. Use only on devices you own or have explicit permission to test
2. This tool is for educational and authorized security testing only
3. Unauthorized use may be illegal and violate privacy laws
4. Always comply with local laws and regulations

Installation Notes:
1. Make sure ADB is installed: pkg install android-tools
2. Enable USB debugging on target Android device
3. Some features require root access

Usage:
1. Run: python HacknDroid.py
2. Select from the main menu
3. Choose the tool you want to use
4. Follow on-screen instructions

Available Tools:
• APK Analyzer - Analyze Android APK files
• Network Scanner - Scan network for Android devices
• Device Info - Gather information about connected Android devices
• Vulnerability Scanner - Scan for common Android vulnerabilities
• ADB Tools - Collection of ADB commands and utilities

Legal Disclaimer:
The user is solely responsible for any misuse of this tool.
Always obtain proper authorization before testing any device or network.
"""
                with open(help_file, 'w') as f:
                    f.write(help_content)
                print(f"{Y}[*] Installing required dependencies...{E}")
                UltimateToolManager.run_cmd(f"cd {tool_dir} && pip install -r requirements.txt")
                print(f"{Y}[*] Installing Android tools...{E}")
                UltimateToolManager.run_cmd("pkg install -y android-tools")
                UltimateToolManager.run_cmd("pkg install -y apktool")
                print(f"{Y}[*] Setting up APK tools...{E}")
                UltimateToolManager.run_cmd("pip install androguard")
            elif tool['id'] == "sn1per":
                print(f"{Y}[*] Setting up Sn1per...{E}")
                # Sn1per يتطلب تثبيت خاص
                UltimateToolManager.run_cmd(f"chmod +x {tool_dir}/*.sh")
                UltimateToolManager.run_cmd(f"chmod +x {tool_dir}/*.py")
                
                # إنشاء ملف المساعدة
                help_file = tool_dir / "HELP.txt"
                help_content = """=== Sn1per Help ===

Automated Penetration Testing Reconnaissance Scanner

Description:
Sn1per is an automated scanner that can be used during a penetration test to 
enumerate and scan for vulnerabilities. It's a professional tool used by 
security professionals for reconnaissance and information gathering.

Features:
• Automated reconnaissance scanning
• Subdomain enumeration
• Port scanning with Nmap integration
• Vulnerability scanning
• Web application testing
• CMS detection and scanning
• Report generation in multiple formats
• Integration with other security tools

Requirements:
1. Linux-based system (Kali Linux, Parrot OS recommended)
2. Root access for some features
3. Internet connection
4. Git and basic dependencies

Important Notes:
1. Use only on systems you own or have explicit permission to test
2. This tool is for educational and authorized security testing only
3. Unauthorized scanning may be illegal
4. Always comply with local laws and regulations

Installation Notes for Termux:
1. Some features may be limited on Termux
2. Requires additional setup for full functionality
3. Nmap and other tools need to be installed separately

Usage:
1. Run: sudo sniper
2. Select target type (single, domain, CIDR)
3. Choose scan type (recon, discovery, full)
4. Enter target
5. Review results in reports directory

Scan Types:
• recon: Passive reconnaissance only
• discovery: Active scanning without exploitation
• full: Comprehensive scanning with exploitation

Legal Disclaimer:
The user is solely responsible for any misuse of this tool.
Always obtain proper authorization before testing any system or network.
"""
                with open(help_file, 'w') as f:
                    f.write(help_content)
                
                print(f"{Y}[*] Installing required dependencies for Sn1per...{E}")
                # تثبيت الأدوات الأساسية
                UltimateToolManager.run_cmd("pkg install -y nmap")
                UltimateToolManager.run_cmd("pkg install -y git python python-pip")
                UltimateToolManager.run_cmd("pkg install -y curl wget")
                
                # تثبيت أدوات إضافية لـ Sn1per
                print(f"{Y}[*] Installing additional tools for Sn1per...{E}")
                UltimateToolManager.run_cmd("pkg install -y hydra sqlmap")
                UltimateToolManager.run_cmd("pip install requests beautifulsoup4")
                
                # إنشاء رابط رمزي لـ Sn1per
                sniper_executable = tool_dir / "sniper"
                if sniper_executable.exists():
                    UltimateToolManager.run_cmd(f"chmod +x {sniper_executable}")
                    # محاولة إنشاء رابط في المسار
                    UltimateToolManager.run_cmd(f"ln -sf {sniper_executable} /data/data/com.termux/files/usr/bin/sniper 2>/dev/null || true")
                
                print(f"{Y}[*] Sn1per setup completed!{E}")
                print(f"{C}[*] Note: Some Sn1per features may require additional setup on Termux{E}")
            
            elif tool['id'] == "termux-adb-removal":
                print(f"{Y}[*] Setting up Termux ADB Removal Tool...{E}")
                # منح صلاحيات التنفيذ للملف
                UltimateToolManager.run_cmd(f"chmod +x {tool_dir}/RemoveTools.sh")
                
                # إنشاء ملف المساعدة
                help_file = tool_dir / "HELP.txt"
                help_content = """=== Termux ADB Removal Tool Help ===

Description:
This tool removes ADB (Android Debug Bridge) tools and cleans up
Termux installation to fix issues or remove unwanted components.

Features:
• Remove ADB tools completely
• Clean Termux installation
• Fix common ADB-related issues
• Remove configuration files
• Clean package cache

Important Notes:
1. This tool will remove ADB and related components
2. Make sure to backup important data before running
3. You may need to reinstall ADB if you need it later
4. Some tools may stop working after ADB removal

What will be removed:
• ADB (Android Debug Bridge)
• Fastboot tools
• ADB configuration files
• ADB-related packages
• Temporary files

Usage:
1. Run: bash RemoveTools.sh
2. Follow on-screen instructions
3. Confirm removal when prompted
4. Restart Termux if needed

Warning:
• This action cannot be undone
• Some Android testing tools may require ADB
• Only run if you're sure you want to remove ADB
"""
                with open(help_file, 'w') as f:
                    f.write(help_content)
                
                print(f"{Y}[*] Termux ADB Removal Tool ready!{E}")
                print(f"{C}[*] Location: {tool_dir}/RemoveTools.sh{E}")
            
            # تثبيت المتطلبات العامة
            req_file = tool_dir / "requirements.txt"
            if req_file.exists():
                print(f"{Y}[*] Installing requirements...{E}")
                UltimateToolManager.run_cmd(f"cd {tool_dir} && pip install -r requirements.txt")
        
        print(f"\n{G}[✓] Installation completed!{E}")
    
    @staticmethod
    def run_tool(tool_num):
        """تشغيل أداة محددة"""
        tool = UltimateToolManager.TOOLS_DATABASE.get(tool_num)
        if not tool:
            print(f"{R}[!] Invalid tool number{E}")
            return
        
        tool_dir = TOOLS_DIR / tool['id']
        
        if tool['repo'] == "package":
            # تشغيل حزمة مثبتة
            print(f"\n{G}[*] Running {tool['name']}...{E}")
            print(f"{C}{'='*50}{E}")
            
            if tool['id'] == "hashcat":
                print(f"{Y}[*] Hashcat Usage Examples:{E}")
                print(f"{W}  hashcat -b                    # Benchmark{E}")
                print(f"{W}  hashcat -m 0 hash.txt wordlist.txt{E}")
                print(f"{W}  hashcat --help                # Show all options{E}")
                print(f"{C}{'='*50}{E}")
                os.system("hashcat --help")
            elif tool['id'] == "ngrok":
                print(f"{Y}[*] Ngrok Usage:{E}")
                print(f"{W}  ngrok authtoken YOUR_TOKEN     # Set auth token{E}")
                print(f"{W}  ngrok http 8080                # Tunnel port 8080{E}")
                print(f"{W}  ngrok tcp 22                   # Tunnel SSH{E}")
                print(f"{C}{'='*50}{E}")
                os.system("ngrok --help")
            else:
                os.system(tool['cmd'])
        else:
            # تشغيل أداة من GitHub
            if tool_dir.exists():
                print(f"\n{G}[*] Running {tool['name']}...{E}")
                print(f"{C}{'='*50}{E}")
                
                if tool['id'] == "fpha":
                    print(f"{Y}[*] FPHA.sh - Facebook Phishing Attack Tool{E}")
                    print(f"{W}  Description: Advanced phishing tool with 37+ Facebook pages{E}")
                    print(f"{W}  Features:{E}")
                    print(f"{W}    • 37+ Different phishing pages{E}")
                    print(f"{W}    • Automatic IP tracking{E}")
                    print(f"{W}    • Location tracking{E}")
                    print(f"{W}    • User-friendly interface{E}")
                    print(f"{W}  Important Notes:{E}")
                    print(f"{W}    • For EDUCATIONAL PURPOSES ONLY{E}")
                    print(f"{W}    • Use only with explicit permission{E}")
                    print(f"{W}    • Phishing without consent is ILLEGAL{E}")
                    print(f"{W}  Requirements:{E}")
                    print(f"{W}    • Web server (Apache/Nginx){E}")
                    print(f"{W}    • PHP support{E}")
                    print(f"{W}    • Internet connection{E}")
                    print(f"{C}{'='*50}{E}")
                    
                    fpha_script = tool_dir / "fpha.sh"
                    if fpha_script.exists():
                        print(f"{G}[*] Found main script: fpha.sh{E}")
                        
                        # عرض ملف المساعدة أولاً
                        help_file = tool_dir / "HELP.txt"
                        if help_file.exists():
                            with open(help_file, 'r') as f:
                                print(f"\n{Y}Help Content:{E}")
                                print(f"{W}{f.read()}{E}")
                        
                        print(f"\n{Y}Would you like to:{E}")
                        print(f"  {C}[1] {W}Run FPHA.sh now{E}")
                        print(f"  {C}[2] {W}View available pages{E}")
                        print(f"  {C}[3] {W}View README file{E}")
                        print(f"  {C}[4] {W}Check system requirements{E}")
                        print(f"  {C}[5] {W}Setup web server{E}")
                        
                        choice = input(f"\n{C}Select option: {W}").strip()
                        
                        if choice == "1":
                            print(f"{R}[!] LEGAL DISCLAIMER:{E}")
                            print(f"{R}This tool is for EDUCATIONAL PURPOSES ONLY.{E}")
                            print(f"{R}Use only on networks you own or have EXPLICIT PERMISSION to test.{E}")
                            print(f"{R}Phishing without consent is ILLEGAL in most countries.{E}")
                            confirm = input(f"\n{C}Do you accept these terms? (y/n): {W}").lower()
                            if confirm == 'y':
                                print(f"{Y}[*] Starting FPHA.sh...{E}")
                                os.system(f"cd {tool_dir} && bash fpha.sh")
                            else:
                                print(f"{G}[*] Operation cancelled.{E}")
                        elif choice == "2":
                            print(f"\n{Y}Available Facebook Phishing Pages (37+):{E}")
                            print(f"{W}1. Standard Facebook Login Page{E}")
                            print(f"{W}2. Security Check Page{E}")
                            print(f"{W}3. Copyright Violation Page{E}")
                            print(f"{W}4. Account Verification Page{E}")
                            print(f"{W}5. Suspicious Activity Page{E}")
                            print(f"{W}6. Login Approval Page{E}")
                            print(f"{W}7. Update Information Page{E}")
                            print(f"{W}8. Privacy Policy Update{E}")
                            print(f"{W}9. Account Recovery Page{E}")
                            print(f"{W}10. Two-Factor Authentication Page{E}")
                            print(f"{W}... and 27+ more specialized pages{E}")
                            input(f"\n{Y}Press Enter to continue...{E}")
                        elif choice == "3":
                            readme_files = list(tool_dir.glob("README*"))
                            if readme_files:
                                with open(readme_files[0], 'r') as f:
                                    print(f"\n{Y}README Content:{E}")
                                    print(f"{W}{f.read()[:500]}...{E}")
                            else:
                                print(f"{R}[!] README file not found{E}")
                            input(f"\n{Y}Press Enter to continue...{E}")
                        elif choice == "4":
                            print(f"\n{Y}System Requirements Check:{E}")
                            print(f"{W}1. Web Server: {E}")
                            os.system("which apache2 2>/dev/null || which nginx 2>/dev/null || echo '  Not found. Install with: pkg install apache2'")
                            print(f"{W}2. PHP: {E}")
                            os.system("which php 2>/dev/null || echo '  Not found. Install with: pkg install php'")
                            print(f"{W}3. Curl: {E}")
                            os.system("which curl 2>/dev/null || echo '  Not found. Install with: pkg install curl'")
                            print(f"{W}4. Git: {E}")
                            os.system("which git 2>/dev/null || echo '  Not found. Install with: pkg install git'")
                            print(f"{W}5. Storage space: {E}")
                            os.system("df -h . | tail -1")
                            input(f"\n{Y}Press Enter to continue...{E}")
                        elif choice == "5":
                            print(f"\n{Y}Web Server Setup:{E}")
                            print(f"{W}1. Install Apache: pkg install apache2{E}")
                            print(f"{W}2. Install PHP: pkg install php{E}")
                            print(f"{W}3. Start Apache: apachectl start{E}")
                            print(f"{W}4. Copy pages to web directory:{E}")
                            print(f"{W}   cp -r {tool_dir}/pages/ /data/data/com.termux/files/usr/share/apache2/default-site/htdocs/{E}")
                            print(f"{W}5. Check if running: curl http://localhost{E}")
                            input(f"\n{Y}Press Enter to continue...{E}")
                        else:
                            print(f"{R}[!] Invalid choice{E}")
                    else:
                        print(f"{R}[!] Main script fpha.sh not found. Install again.{E}")
                
                elif tool['id'] == "ngrok":
                    # لـ Ngrok تأكد من وجود ثنائي
                    ngrok_binary = tool_dir / "ngrok"
                    if ngrok_binary.exists():
                        print(f"{Y}[*] Starting Ngrok...{E}")
                        print(f"{W}Note: You need to set your auth token first:{E}")
                        print(f"{W}  {ngrok_binary} authtoken YOUR_TOKEN{E}")
                        os.system(f"cd {tool_dir} && ./ngrok --help")
                    else:
                        print(f"{R}[!] Ngrok binary not found. Please install again.{E}")
                elif tool['id'] == "android-pin-bruteforce":
                    print(f"{Y}[*] Android PIN Bruteforce Usage:{E}")
                    print(f"{W}  python android_pin_bruteforce.py -h        # Show help{E}")
                    print(f"{W}  python android_pin_bruteforce.py -d 5      # Crack 5-digit PIN{E}")
                    print(f"{W}  python android_pin_bruteforce.py -d 4 -s   # Crack 4-digit with skip{E}")
                    print(f"{C}{'='*50}{E}")
                    os.system(f"cd {tool_dir} && {tool['cmd']} -h")
                elif tool['id'] == "free-proxy":
                    print(f"{Y}[*] Free Proxy Usage:{E}")
                    print(f"{W}  python3 Free-Proxy.py --help              # Show help{E}")
                    print(f"{W}  python3 Free-Proxy.py --country US        # Proxies from US{E}")
                    print(f"{W}  python3 Free-Proxy.py --type http         # HTTP proxies only{E}")
                    print(f"{W}  python3 Free-Proxy.py --check             # Check proxies{E}")
                    print(f"{C}{'='*50}{E}")
                    os.system(f"cd {tool_dir} && {tool['cmd']} --help")
                elif tool['id'] == "sara":
                    print(f"{Y}[*] SARA Usage:{E}")
                    print(f"{W}  SARA - Synthetic Aperture Radar Analysis Tool{E}")
                    print(f"{W}  Usage: python sara.py [options]{E}")
                    print(f"{W}  Options:{E}")
                    print(f"{W}    -h, --help     Show help message{E}")
                    print(f"{W}    -v, --version  Show version{E}")
                    print(f"{W}    -i, --input    Input file{E}")
                    print(f"{W}    -o, --output   Output directory{E}")
                    print(f"{C}{'='*50}{E}")
                    os.system(f"cd {tool_dir} && {tool['cmd']} --help")
                elif tool['id'] == "adb-toolkit":
                    print(f"{Y}[*] ADB Toolkit Usage:{E}")
                    print(f"{W}  ADB Toolkit - Android Debug Bridge Tools Collection{E}")
                    print(f"{W}  Usage: python adb-toolkit.py{E}")
                    print(f"{W}  Features:{E}")
                    print(f"{W}    • Connect to Android devices via ADB{E}")
                    print(f"{W}    • Device information extraction{E}")
                    print(f"{W}    • File transfer operations{E}")
                    print(f"{W}    • Screenshot capture{E}")
                    print(f"{W}    • Shell access and commands{E}")
                    print(f"{W}    • App management (install/uninstall){E}")
                    print(f"{W}  Requirements:{E}")
                    print(f"{W}    • USB debugging enabled on target device{E}")
                    print(f"{W}    • ADB installed on your system{E}")
                    print(f"{W}    • Device connected via USB/WiFi{E}")
                    print(f"{C}{'='*50}{E}")
                    os.system(f"cd {tool_dir} && {tool['cmd']}")
                elif tool['id'] == "telegram-ip-getter":
                    print(f"{Y}[*] Telegram IP Getter Usage:{E}")
                    print(f"{W}  Telegram IP Getter - Get IP from Telegram users via voice calls{E}")
                    print(f"{W}  Features:{E}")
                    print(f"{W}    • Get IP address via Telegram voice calls{E}")
                    print(f"{W}    • Support for multiple accounts{E}")
                    print(f"{W}    • Save results to log file{E}")
                    print(f"{W}    • User-friendly interactive interface{E}")
                    print(f"{W}  Requirements:{E}")
                    print(f"{W}    • Telegram API credentials (api_id and api_hash){E}")
                    print(f"{W}    • Active Telegram account with phone number{E}")
                    print(f"{W}    • Internet connection{E}")
                    print(f"{W}  How to get API credentials:{E}")
                    print(f"{W}    1. Go to https://my.telegram.org{E}")
                    print(f"{W}    2. Log in with your Telegram account{E}")
                    print(f"{W}    3. Create new application{E}")
                    print(f"{W}    4. Copy api_id and api_hash{E}")
                    print(f"{W}  Legal Notice:{E}")
                    print(f"{W}    • For educational purposes only{E}")
                    print(f"{W}    • Always get proper authorization{E}")
                    print(f"{W}    • Respect privacy laws and regulations{E}")
                    print(f"{C}{'='*50}{E}")
                    
                    # البحث عن الملف الرئيسي
                    tgi_files = list(tool_dir.glob("*.py"))
                    if tgi_files:
                        main_file = tgi_files[0]
                        print(f"{G}[*] Found main file: {main_file.name}{E}")
                        
                        # عرض ملف المساعدة أولاً
                        help_file = tool_dir / "HELP.txt"
                        if help_file.exists():
                            with open(help_file, 'r') as f:
                                print(f"\n{Y}Help Content:{E}")
                                print(f"{W}{f.read()}{E}")
                        
                        print(f"\n{Y}Would you like to:{E}")
                        print(f"  {C}[1] {W}Run the tool now{E}")
                        print(f"  {C}[2] {W}See more usage examples{E}")
                        print(f"  {C}[3] {W}View README file{E}")
                        
                        choice = input(f"\n{C}Select option: {W}").strip()
                        
                        if choice == "1":
                            os.system(f"cd {tool_dir} && python3 {main_file.name}")
                        elif choice == "2":
                            print(f"\n{Y}Usage Examples:{E}")
                            print(f"{W}1. Basic usage:{E}")
                            print(f"{C}   python3 {main_file.name}{E}")
                            print(f"{W}2. With specific config:{E}")
                            print(f"{C}   python3 {main_file.name} --config myconfig.json{E}")
                            print(f"{W}3. Help command:{E}")
                            print(f"{C}   python3 {main_file.name} --help{E}")
                            input(f"\n{Y}Press Enter to continue...{E}")
                        elif choice == "3":
                            readme_files = list(tool_dir.glob("README*"))
                            if readme_files:
                                with open(readme_files[0], 'r') as f:
                                    print(f"\n{Y}README Content:{E}")
                                    print(f"{W}{f.read()[:500]}...{E}")
                            else:
                                print(f"{R}[!] README file not found{E}")
                            input(f"\n{Y}Press Enter to continue...{E}")
                    else:
                        print(f"{R}[!] Main Python file not found in the repository{E}")
                elif tool['id'] == "telegram-video-ext-poc":
                    print(f"{Y}[*] Telegram Video Extension PoC Usage:{E}")
                    print(f"{W}  Proof of Concept: Video Extension Manipulation Vulnerability{E}")
                    print(f"{W}  Description: Demonstrates how video file extensions can be manipulated{E}")
                    print(f"{W}               in Telegram to potentially bypass security checks.{E}")
                    print(f"{W}  Features:{E}")
                    print(f"{W}    • Modify video file extensions{E}")
                    print(f"{W}    • Test file upload vulnerabilities{E}")
                    print(f"{W}    • Analyze Telegram's file handling mechanisms{E}")
                    print(f"{W}  Important Notes:{E}")
                    print(f"{W}    • This is a Proof-of-Concept (PoC) for educational purposes only{E}")
                    print(f"{W}    • Never use this tool for malicious purposes{E}")
                    print(f"{W}    • Always have proper authorization before testing{E}")
                    print(f"{W}    • Respect privacy and legal boundaries{E}")
                    print(f"{W}  Legal Disclaimer:{E}")
                    print(f"{W}    The developer is not responsible for any misuse of this tool.{E}")
                    print(f"{W}    Use only for authorized security testing and education.{E}")
                    print(f"{C}{'='*50}{E}")
                    
                    # البحث عن الملف الرئيسي
                    poc_files = list(tool_dir.glob("*.py"))
                    if poc_files:
                        main_file = poc_files[0]
                        print(f"{G}[*] Found main file: {main_file.name}{E}")
                        
                        # عرض ملف المساعدة أولاً
                        help_file = tool_dir / "HELP.txt"
                        if help_file.exists():
                            with open(help_file, 'r') as f:
                                print(f"\n{Y}Help Content:{E}")
                                print(f"{W}{f.read()}{E}")
                        
                        print(f"\n{Y}Would you like to:{E}")
                        print(f"  {C}[1] {W}Run the tool now{E}")
                        print(f"  {C}[2] {W}View demonstration examples{E}")
                        print(f"  {C}[3] {W}View README file{E}")
                        print(f"  {C}[4] {W}Show available video formats{E}")
                        
                        choice = input(f"\n{C}Select option: {W}").strip()
                        
                        if choice == "1":
                            os.system(f"cd {tool_dir} && python3 {main_file.name}")
                        elif choice == "2":
                            print(f"\n{Y}Demonstration Examples:{E}")
                            print(f"{W}1. Basic extension manipulation:{E}")
                            print(f"{C}   python3 {main_file.name} -i video.mp4 -o video.exe{E}")
                            print(f"{W}2. Test multiple extensions:{E}")
                            print(f"{C}   python3 {main_file.name} -i input.mp4 --test-all{E}")
                            print(f"{W}3. Generate test files:{E}")
                            print(f"{C}   python3 {main_file.name} --generate-test-files{E}")
                            print(f"{W}4. Check file type detection:{E}")
                            print(f"{C}   python3 {main_file.name} --check-detection file.mp4{E}")
                            input(f"\n{Y}Press Enter to continue...{E}")
                        elif choice == "3":
                            readme_files = list(tool_dir.glob("README*"))
                            if readme_files:
                                with open(readme_files[0], 'r') as f:
                                    print(f"\n{Y}README Content:{E}")
                                    print(f"{W}{f.read()[:500]}...{E}")
                            else:
                                print(f"{R}[!] README file not found{E}")
                            input(f"\n{Y}Press Enter to continue...{E}")
                        elif choice == "4":
                            print(f"\n{Y}Supported Video Formats:{E}")
                            print(f"{W}  • MP4 (Most common){E}")
                            print(f"{W}  • AVI{E}")
                            print(f"{W}  • MOV{E}")
                            print(f"{W}  • WMV{E}")
                            print(f"{W}  • FLV{E}")
                            print(f"{W}  • MKV{E}")
                            print(f"{W}  • WEBM{E}")
                            print(f"\n{Y}Testable Extensions:{E}")
                            print(f"{W}  • .exe (Executable){E}")
                            print(f"{W}  • .bat (Batch file){E}")
                            print(f"{W}  • .sh (Shell script){E}")
                            print(f"{W}  • .apk (Android app){E}")
                            print(f"{W}  • .zip (Archive){E}")
                            print(f"{W}  • .pdf (Document){E}")
                            input(f"\n{Y}Press Enter to continue...{E}")
                    else:
                        print(f"{R}[!] Main Python file not found in the repository{E}")
                elif tool['id'] == "wifipumpkin3":
                    print(f"{Y}[*] WiFi Pumpkin 3 Usage:{E}")
                    print(f"{W}  WiFi Pumpkin 3 - Wireless Security Auditing Tool for Rogue AP Attacks{E}")
                    print(f"{W}  Features:{E}")
                    print(f"{W}    • Create rogue access points (Evil Twin){E}")
                    print(f"{W}    • Captive portal for credential harvesting{E}")
                    print(f"{W}    • DNS spoofing and phishing attacks{E}")
                    print(f"{W}    • Deauthentication attacks{E}")
                    print(f"{W}    • Network traffic monitoring{E}")
                    print(f"{W}    • SSL stripping capabilities{E}")
                    print(f"{W}  Requirements:{E}")
                    print(f"{W}    • Wireless adapter supporting monitor mode{E}")
                    print(f"{W}    • Root access recommended{E}")
                    print(f"{W}    • Python 3.x with required dependencies{E}")
                    print(f"{W}  Important Notes:{E}")
                    print(f"{W}    • Use only on networks you own or have explicit permission to test{E}")
                    print(f"{W}    • This tool is for educational and authorized security testing only{E}")
                    print(f"{W}    • Unauthorized use may be illegal{E}")
                    print(f"{W}    • Always comply with local laws and regulations{E}")
                    print(f"{C}{'='*50}{E}")
                    
                    # البحث عن الملف الرئيسي
                    wifipumpkin_files = list(tool_dir.glob("*.py"))
                    if wifipumpkin_files:
                        main_file = wifipumpkin_files[0]
                        print(f"{G}[*] Found main file: {main_file.name}{E}")
                        
                        # عرض ملف المساعدة أولاً
                        help_file = tool_dir / "HELP.txt"
                        if help_file.exists():
                            with open(help_file, 'r') as f:
                                print(f"\n{Y}Help Content:{E}")
                                print(f"{W}{f.read()}{E}")
                        
                        print(f"\n{Y}Would you like to:{E}")
                        print(f"  {C}[1] {W}Run the tool now{E}")
                        print(f"  {C}[2] {W}View usage examples{E}")
                        print(f"  {C}[3] {W}View README file{E}")
                        print(f"  {C}[4] {W}Check system requirements{E}")
                        
                        choice = input(f"\n{C}Select option: {W}").strip()
                        
                        if choice == "1":
                            print(f"{Y}[*] Starting WiFi Pumpkin 3...{E}")
                            print(f"{Y}[*] Note: Some features may require root access{E}")
                            os.system(f"cd {tool_dir} && python3 {main_file.name}")
                        elif choice == "2":
                            print(f"\n{Y}Usage Examples:{E}")
                            print(f"{W}1. Basic usage:{E}")
                            print(f"{C}   python3 {main_file.name}{E}")
                            print(f"{W}2. Create rogue AP:{E}")
                            print(f"{C}   python3 {main_file.name} --mode rogue-ap{E}")
                            print(f"{W}3. Start captive portal:{E}")
                            print(f"{C}   python3 {main_file.name} --mode captive-portal{E}")
                            print(f"{W}4. Deauth attack:{E}")
                            print(f"{C}   python3 {main_file.name} --mode deauth{E}")
                            print(f"{W}5. Help command:{E}")
                            print(f"{C}   python3 {main_file.name} --help{E}")
                            input(f"\n{Y}Press Enter to continue...{E}")
                        elif choice == "3":
                            readme_files = list(tool_dir.glob("README*"))
                            if readme_files:
                                with open(readme_files[0], 'r') as f:
                                    print(f"\n{Y}README Content:{E}")
                                    print(f"{W}{f.read()[:500]}...{E}")
                            else:
                                print(f"{R}[!] README file not found{E}")
                            input(f"\n{Y}Press Enter to continue...{E}")
                        elif choice == "4":
                            print(f"\n{Y}System Requirements Check:{E}")
                            print(f"{W}1. Wireless adapter with monitor mode support: {E}")
                            os.system("iw list 2>/dev/null | grep -i monitor || echo '  Not detected (external adapter may be needed)'")
                            print(f"{W}2. Python version: {E}")
                            os.system("python3 --version")
                            print(f"{W}3. Required packages: {E}")
                            os.system("pip list | grep -E 'scapy|netifaces' || echo '  Some packages may need installation'")
                            print(f"{W}4. Network tools: {E}")
                            os.system("which iwconfig airmon-ng 2>/dev/null || echo '  Some tools not found'")
                            input(f"\n{Y}Press Enter to continue...{E}")
                    else:
                        print(f"{R}[!] Main Python file not found in the repository{E}")
                elif tool['id'] == "hackndroid":
                    print(f"{Y}[*] HacknDroid Usage:{E}")
                    print(f"{W}  HacknDroid - Android Penetration Testing and Hacking Tools Collection{E}")
                    print(f"{W}  Features:{E}")
                    print(f"{W}    • Android vulnerability scanning{E}")
                    print(f"{W}    • APK analysis and decompilation{E}")
                    print(f"{W}    • Network security testing for Android{E}")
                    print(f"{W}    • Android device information gathering{E}")
                    print(f"{W}    • Security assessment tools{E}")
                    print(f"{W}    • Exploitation framework for Android{E}")
                    print(f"{W}  Requirements:{E}")
                    print(f"{W}    • Termux with Python 3.x{E}")
                    print(f"{W}    • ADB (Android Debug Bridge){E}")
                    print(f"{W}    • Root access (for some features){E}")
                    print(f"{W}    • Android device or emulator{E}")
                    print(f"{W}  Important Notes:{E}")
                    print(f"{W}    • Use only on devices you own or have explicit permission to test{E}")
                    print(f"{W}    • This tool is for educational and authorized security testing only{E}")
                    print(f"{W}    • Unauthorized use may be illegal and violate privacy laws{E}")
                    print(f"{W}    • Always comply with local laws and regulations{E}")
                    print(f"{C}{'='*50}{E}")
                    
                    # البحث عن الملف الرئيسي
                    hackndroid_files = list(tool_dir.glob("*.py"))
                    if hackndroid_files:
                        main_file = hackndroid_files[0]
                        print(f"{G}[*] Found main file: {main_file.name}{E}")
                        
                        # عرض ملف المساعدة أولاً
                        help_file = tool_dir / "HELP.txt"
                        if help_file.exists():
                            with open(help_file, 'r') as f:
                                print(f"\n{Y}Help Content:{E}")
                                print(f"{W}{f.read()}{E}")
                        
                        print(f"\n{Y}Would you like to:{E}")
                        print(f"  {C}[1] {W}Run the tool now{E}")
                        print(f"  {C}[2] {W}View available tools{E}")
                        print(f"  {C}[3] {W}View README file{E}")
                        print(f"  {C}[4] {W}Check Android tools installation{E}")
                        
                        choice = input(f"\n{C}Select option: {W}").strip()
                        
                        if choice == "1":
                            print(f"{Y}[*] Starting HacknDroid...{E}")
                            print(f"{Y}[*] Note: Make sure ADB is installed and USB debugging is enabled{E}")
                            os.system(f"cd {tool_dir} && python {main_file.name}")
                        elif choice == "2":
                            print(f"\n{Y}Available Tools in HacknDroid:{E}")
                            print(f"{W}1. APK Analyzer - Analyze Android APK files{E}")
                            print(f"{W}2. Network Scanner - Scan network for Android devices{E}")
                            print(f"{W}3. Device Info - Gather information about connected Android devices{E}")
                            print(f"{W}4. Vulnerability Scanner - Scan for common Android vulnerabilities{E}")
                            print(f"{W}5. ADB Tools - Collection of ADB commands and utilities{E}")
                            print(f"{W}6. Reverse Engineering Tools - APK decompilation and analysis{E}")
                            input(f"\n{Y}Press Enter to continue...{E}")
                        elif choice == "3":
                            readme_files = list(tool_dir.glob("README*"))
                            if readme_files:
                                with open(readme_files[0], 'r') as f:
                                    print(f"\n{Y}README Content:{E}")
                                    print(f"{W}{f.read()[:500]}...{E}")
                            else:
                                print(f"{R}[!] README file not found{E}")
                            input(f"\n{Y}Press Enter to continue...{E}")
                        elif choice == "4":
                            print(f"\n{Y}Android Tools Installation Check:{E}")
                            print(f"{W}1. ADB installation: {E}")
                            os.system("which adb || echo '  ADB not found. Install with: pkg install android-tools'")
                            print(f"{W}2. APKTool installation: {E}")
                            os.system("which apktool || echo '  APKTool not found. Install with: pkg install apktool'")
                            print(f"{W}3. Python packages: {E}")
                            os.system("pip list | grep -E 'androguard|pydantic' || echo '  Some Python packages may need installation'")
                            print(f"{W}4. USB Debugging: {E}")
                            print(f"   On Android device: Settings > Developer options > USB debugging{E}")
                            input(f"\n{Y}Press Enter to continue...{E}")
                    else:
                        print(f"{R}[!] Main Python file not found in the repository{E}")
                elif tool['id'] == "sn1per":
                    print(f"{Y}[*] Sn1per Usage:{E}")
                    print(f"{W}  Sn1per - Automated Penetration Testing Reconnaissance Scanner{E}")
                    print(f"{W}  Features:{E}")
                    print(f"{W}    • Automated reconnaissance scanning{E}")
                    print(f"{W}    • Subdomain enumeration{E}")
                    print(f"{W}    • Port scanning with Nmap integration{E}")
                    print(f"{W}    • Vulnerability scanning{E}")
                    print(f"{W}    • Web application testing{E}")
                    print(f"{W}    • CMS detection and scanning{E}")
                    print(f"{W}    • Report generation in multiple formats{E}")
                    print(f"{W}    • Integration with other security tools{E}")
                    print(f"{W}  Requirements:{E}")
                    print(f"{W}    • Linux-based system (Kali Linux, Parrot OS recommended){E}")
                    print(f"{W}    • Root access for some features{E}")
                    print(f"{W}    • Internet connection{E}")
                    print(f"{W}    • Git and basic dependencies{E}")
                    print(f"{W}  Important Notes:{E}")
                    print(f"{W}    • Use only on systems you own or have explicit permission to test{E}")
                    print(f"{W}    • This tool is for educational and authorized security testing only{E}")
                    print(f"{W}    • Unauthorized scanning may be illegal{E}")
                    print(f"{W}    • Always comply with local laws and regulations{E}")
                    print(f"{C}{'='*50}{E}")
                    
                    # البحث عن الملف الرئيسي
                    sniper_files = list(tool_dir.glob("*.sh"))
                    if not sniper_files:
                        sniper_files = list(tool_dir.glob("sniper"))
                    
                    if sniper_files:
                        main_file = sniper_files[0]
                        print(f"{G}[*] Found main file: {main_file.name}{E}")
                        
                        # عرض ملف المساعدة أولاً
                        help_file = tool_dir / "HELP.txt"
                        if help_file.exists():
                            with open(help_file, 'r') as f:
                                print(f"\n{Y}Help Content:{E}")
                                print(f"{W}{f.read()}{E}")
                        
                        print(f"\n{Y}Would you like to:{E}")
                        print(f"  {C}[1] {W}Run Sn1per now{E}")
                        print(f"  {C}[2] {W}View usage examples{E}")
                        print(f"  {C}[3] {W}View README file{E}")
                        print(f"  {C}[4] {W}Check system requirements{E}")
                        print(f"  {C}[5] {W}Show available scan types{E}")
                        
                        choice = input(f"\n{C}Select option: {W}").strip()
                        
                        if choice == "1":
                            print(f"{Y}[*] Starting Sn1per...{E}")
                            print(f"{Y}[*] Note: Some features may require root access{E}")
                            print(f"{Y}[*] Note: Termux may have limitations with some Sn1per features{E}")
                            
                            # محاولة تشغيل Sn1per
                            if main_file.suffix == ".sh":
                                os.system(f"cd {tool_dir} && bash {main_file.name}")
                            else:
                                os.system(f"cd {tool_dir} && ./{main_file.name}")
                        elif choice == "2":
                            print(f"\n{Y}Sn1per Usage Examples:{E}")
                            print(f"{W}1. Basic reconnaissance scan:{E}")
                            print(f"{C}   sudo sniper -t example.com -m recon -w /root/reports/{E}")
                            print(f"{W}2. Full penetration test scan:{E}")
                            print(f"{C}   sudo sniper -t 192.168.1.0/24 -m full -w /root/reports/{E}")
                            print(f"{W}3. Discovery scan without exploitation:{E}")
                            print(f"{C}   sudo sniper -t example.com -m discovery -w /root/reports/{E}")
                            print(f"{W}4. Port scan only:{E}")
                            print(f"{C}   sudo sniper -t 192.168.1.1 -m port -w /root/reports/{E}")
                            print(f"{W}5. Web application scan:{E}")
                            print(f"{C}   sudo sniper -t example.com -m web -w /root/reports/{E}")
                            print(f"{W}6. Show help:{E}")
                            print(f"{C}   sudo sniper --help{E}")
                            input(f"\n{Y}Press Enter to continue...{E}")
                        elif choice == "3":
                            readme_files = list(tool_dir.glob("README*"))
                            if readme_files:
                                with open(readme_files[0], 'r') as f:
                                    print(f"\n{Y}README Content:{E}")
                                    print(f"{W}{f.read()[:500]}...{E}")
                            else:
                                print(f"{R}[!] README file not found{E}")
                            input(f"\n{Y}Press Enter to continue...{E}")
                        elif choice == "4":
                            print(f"\n{Y}System Requirements Check:{E}")
                            print(f"{W}1. Nmap installation: {E}")
                            os.system("which nmap || echo '  Nmap not found. Install with: pkg install nmap'")
                            print(f"{W}2. Python version: {E}")
                            os.system("python3 --version")
                            print(f"{W}3. Required tools: {E}")
                            os.system("which curl wget git || echo '  Some tools not found'")
                            print(f"{W}4. Root access: {E}")
                            os.system("whoami | grep -q 'root' && echo '  Running as root' || echo '  Not running as root (some features may be limited)'")
                            print(f"{W}5. Storage space: {E}")
                            os.system("df -h . | tail -1")
                            input(f"\n{Y}Press Enter to continue...{E}")
                        elif choice == "5":
                            print(f"\n{Y}Available Scan Types in Sn1per:{E}")
                            print(f"{W}• recon: Passive reconnaissance only{E}")
                            print(f"{W}  - Subdomain enumeration{E}")
                            print(f"{W}  - DNS reconnaissance{E}")
                            print(f"{W}  - WHOIS lookup{E}")
                            print(f"{W}  - Passive information gathering{E}")
                            
                            print(f"\n{W}• discovery: Active scanning without exploitation{E}")
                            print(f"{W}  - Port scanning{E}")
                            print(f"{W}  - Service detection{E}")
                            print(f"{W}  - OS detection{E}")
                            print(f"{W}  - Banner grabbing{E}")
                            
                            print(f"\n{W}• full: Comprehensive scanning with exploitation{E}")
                            print(f"{W}  - Full reconnaissance{E}")
                            print(f"{W}  - Vulnerability scanning{E}")
                            print(f"{W}  - Exploitation attempts{E}")
                            print(f"{W}  - Report generation{E}")
                            
                            print(f"\n{W}• port: Port scan only{E}")
                            print(f"{W}• web: Web application testing{E}")
                            print(f"{W}• scan: Network scan{E}")
                            
                            input(f"\n{Y}Press Enter to continue...{E}")
                    else:
                        print(f"{R}[!] Main Sn1per file not found in the repository{E}")
                        print(f"{Y}[*] Looking for installation script...{E}")
                        install_files = list(tool_dir.glob("install*.sh"))
                        if install_files:
                            print(f"{G}[*] Found installation script: {install_files[0].name}{E}")
                            print(f"{Y}Would you like to run the installation script? (y/n): {E}")
                            install_choice = input().lower()
                            if install_choice == 'y':
                                os.system(f"cd {tool_dir} && bash {install_files[0].name}")
                elif tool['id'] == "termux-adb-removal":
                    print(f"{Y}[*] Termux ADB Removal Tool Usage:{E}")
                    print(f"{W}  Termux ADB Removal - Remove ADB tools and clean Termux installation{E}")
                    print(f"{W}  Description: This tool removes ADB (Android Debug Bridge) tools{E}")
                    print(f"{W}               and cleans up Termux installation to fix issues{E}")
                    print(f"{W}               or remove unwanted components.{E}")
                    print(f"{W}  Features:{E}")
                    print(f"{W}    • Remove ADB tools completely{E}")
                    print(f"{W}    • Clean Termux installation{E}")
                    print(f"{W}    • Fix common ADB-related issues{E}")
                    print(f"{W}    • Remove configuration files{E}")
                    print(f"{W}    • Clean package cache{E}")
                    print(f"{W}  Important Notes:{E}")
                    print(f"{W}    • This tool will remove ADB and related components{E}")
                    print(f"{W}    • Make sure to backup important data before running{E}")
                    print(f"{W}    • You may need to reinstall ADB if you need it later{E}")
                    print(f"{W}    • Some tools may stop working after ADB removal{E}")
                    print(f"{W}  What will be removed:{E}")
                    print(f"{W}    • ADB (Android Debug Bridge){E}")
                    print(f"{W}    • Fastboot tools{E}")
                    print(f"{W}    • ADB configuration files{E}")
                    print(f"{W}    • ADB-related packages{E}")
                    print(f"{W}    • Temporary files{E}")
                    print(f"{W}  Warning:{E}")
                    print(f"{W}    • This action cannot be undone{E}")
                    print(f"{W}    • Some Android testing tools may require ADB{E}")
                    print(f"{W}    • Only run if you're sure you want to remove ADB{E}")
                    print(f"{C}{'='*50}{E}")
                    
                    removal_script = tool_dir / "RemoveTools.sh"
                    if removal_script.exists():
                        print(f"{G}[*] Found removal script: {removal_script.name}{E}")
                        
                        # عرض ملف المساعدة أولاً
                        help_file = tool_dir / "HELP.txt"
                        if help_file.exists():
                            with open(help_file, 'r') as f:
                                print(f"\n{Y}Help Content:{E}")
                                print(f"{W}{f.read()}{E}")
                        
                        print(f"\n{Y}Would you like to:{E}")
                        print(f"  {C}[1] {W}Run the removal tool now{E}")
                        print(f"  {C}[2] {W}View what will be removed{E}")
                        print(f"  {C}[3] {W}Show script content{E}")
                        print(f"  {C}[4] {W}Back to menu{E}")
                        
                        choice = input(f"\n{C}Select option: {W}").strip()
                        
                        if choice == "1":
                            print(f"{R}[!] WARNING: This will remove ADB tools!{E}")
                            confirm = input(f"{C}Are you sure you want to continue? (y/n): {W}").lower()
                            if confirm == 'y':
                                print(f"{Y}[*] Running ADB removal tool...{E}")
                                os.system(f"cd {tool_dir} && bash RemoveTools.sh")
                            else:
                                print(f"{G}[*] Operation cancelled.{E}")
                        elif choice == "2":
                            print(f"\n{Y}What will be removed:{E}")
                            print(f"{W}1. ADB (Android Debug Bridge) binary{E}")
                            print(f"{W}2. Fastboot tools{E}")
                            print(f"{W}3. ADB configuration files in ~/.android{E}")
                            print(f"{W}4. ADB-related packages{E}")
                            print(f"{W}5. Temporary ADB files{E}")
                            print(f"{W}6. ADB server processes{E}")
                            print(f"\n{Y}Tools that may be affected:{E}")
                            print(f"{W}• HacknDroid - May require ADB reinstallation{E}")
                            print(f"{W}• ADB Toolkit - Will stop working{E}")
                            print(f"{W}• Android PIN Bruteforce - May require ADB{E}")
                            print(f"{W}• APK Mod Tool - Some features may need ADB{E}")
                            input(f"\n{Y}Press Enter to continue...{E}")
                        elif choice == "3":
                            print(f"\n{Y}Script Preview:{E}")
                            os.system(f"head -20 {removal_script}")
                            print(f"{Y}\n... (showing first 20 lines){E}")
                            input(f"\n{Y}Press Enter to continue...{E}")
                        elif choice == "4":
                            pass
                        else:
                            print(f"{R}[!] Invalid choice{E}")
                    else:
                        print(f"{R}[!] Removal script not found. Install the tool first.{E}")
                else:
                    os.system(f"cd {tool_dir} && {tool['cmd']}")
            else:
                print(f"{R}[!] Tool not installed. Install it first.{E}")
    
    @staticmethod
    def list_tools():
        """عرض جميع الأدوات"""
        print(f"\n{B}{'='*60}{E}")
        print(f"{C}NO.  TOOL NAME           DESCRIPTION{E}")
        print(f"{B}{'='*60}{E}")
        
        for num, tool in UltimateToolManager.TOOLS_DATABASE.items():
            status = f"{G}✓ Installed{E}" if (TOOLS_DIR / tool['id']).exists() or tool['repo'] == "package" else f"{R}✗ Not installed{E}"
            print(f"{Y}[{num:2}] {W}{tool['name']:<18} {C}{tool['desc']}{E}")
            print(f"     Status: {status}")
        
        print(f"{B}{'='*60}{E}")

def show_plus_banner():
    """عرض البانر المحسن"""
    os.system('clear')
    
    banner = f"""
{R}╔══════════════════════════════════════════════════════════╗
{G}║                                                        ║
{G}║  ██╗   ██╗██╗     ████████╗██╗███╗   ███╗ █████╗ ███████╗  ║
{G}║  ██╗   ██║██║     ╚══██╔══╝██║████╗ ████║██╔══██╗██╔════╝  ║
{G}║  ██╗   ██║██║        ██║   ██║██╔████╔██║███████║█████╗    ║
{G}║  ██╗   ██║██║        ██║   ██║██║╚██╔╝██║██╔══██║██╔══╝    ║
{G}║  ╚██████╔╝███████╗   ██║   ██║██║ ╚═╝ ██║██║  ██║███████╗  ║
{G}║   ╚═════╝ ╚══════╝   ╚═╝   ╚═╝╚═╝     ╚═╝╚═╝  ╚═╝╚══════╝  ║
{G}║                                                        ║
{C}║    ULTIMATE HACKING TOOLKIT 2025 PLUS                 ║
{C}║       [Enhanced Edition with FPHA.sh]                 ║
{P}║   + 24 Powerful Tools Including Facebook Phishing     ║
{R}╚══════════════════════════════════════════════════════════╝{E}

    {B}Main Menu:{E}
    {C}[1] {W}Install & Run Tools
    {C}[2] {W}System Tools
    {C}[3] {W}Update Script
    {C}[4] {W}Help
    {C}[0] {W}Exit
    """
    print(banner)

def tools_menu():
    """قائمة الأدوات"""
    while True:
        os.system('clear')
        print(f"{C}{'='*60}{E}")
        print(f"{B}          TOOLS MANAGER - INSTALL & RUN{E}")
        print(f"{C}{'='*60}{E}\n")
        
        UltimateToolManager.list_tools()
        
        print(f"\n{B}Options:{E}")
        print(f"  {Y}[1-{len(UltimateToolManager.TOOLS_DATABASE)}] {W}Install/Run tool")
        print(f"  {Y}[L]    {W}List all tools")
        print(f"  {Y}[A]    {W}Install all tools")
        print(f"  {Y}[B]    {W}Back to main menu")
        
        choice = input(f"\n{C}Select option: {W}").upper().strip()
        
        if choice == "B":
            break
        elif choice == "L":
            UltimateToolManager.list_tools()
            input(f"\n{Y}Press Enter to continue...{E}")
        elif choice == "A":
            install_all_tools()
        elif choice.isdigit() and 1 <= int(choice) <= len(UltimateToolManager.TOOLS_DATABASE):
            tool_menu_single(choice)
        else:
            print(f"{R}[!] Invalid choice{E}")
            time.sleep(1)

def tool_menu_single(tool_num):
    """قائمة لأداة واحدة"""
    tool = UltimateToolManager.TOOLS_DATABASE.get(tool_num)
    if not tool:
        return
    
    while True:
        os.system('clear')
        print(f"{C}{'='*60}{E}")
        print(f"{B}          TOOL: {tool['name']}{E}")
        print(f"{C}{'='*60}{E}")
        print(f"{W}Description: {tool['desc']}{E}\n")
        
        # التحقق من التثبيت
        is_installed = (TOOLS_DIR / tool['id']).exists() or tool['repo'] == "package"
        status = f"{G}✓ Installed{E}" if is_installed else f"{R}✗ Not installed{E}"
        print(f"{Y}Status: {status}{E}\n")
        
        print(f"{B}Options:{E}")
        print(f"  {C}[1] {W}Install/Update tool")
        print(f"  {C}[2] {W}Run tool")
        print(f"  {C}[3] {W}Remove tool")
        print(f"  {C}[4] {W}Back to tools menu")
        
        choice = input(f"\n{C}Select option: {W}").strip()
        
        if choice == "1":
            UltimateToolManager.install_tool(tool_num)
            input(f"\n{Y}Press Enter to continue...{E}")
        elif choice == "2":
            UltimateToolManager.run_tool(tool_num)
            input(f"\n{Y}Press Enter to continue...{E}")
        elif choice == "3":
            remove_tool(tool['id'])
            input(f"\n{Y}Press Enter to continue...{E}")
        elif choice == "4":
            break
        else:
            print(f"{R}[!] Invalid choice{E}")
            time.sleep(1)

def remove_tool(tool_id):
    """إزالة أداة"""
    tool_dir = TOOLS_DIR / tool_id
    if tool_dir.exists():
        print(f"{Y}[!] Removing {tool_id}...{E}")
        try:
            shutil.rmtree(tool_dir)
            print(f"{G}[✓] Tool removed successfully{E}")
        except Exception as e:
            print(f"{R}[X] Error: {e}{E}")
    else:
        print(f"{R}[!] Tool not found{E}")

def install_all_tools():
    """تثبيت جميع الأدوات"""
    print(f"\n{Y}{'='*60}{E}")
    print(f"{B}         INSTALLING ALL TOOLS{E}")
    print(f"{Y}{'='*60}{E}\n")
    
    print(f"{R}[!] Warning: This will take time and storage space{E}")
    confirm = input(f"{C}Continue? (y/n): {W}").lower()
    
    if confirm != 'y':
        return
    
    for num in range(1, len(UltimateToolManager.TOOLS_DATABASE) + 1):
        UltimateToolManager.install_tool(str(num))
        time.sleep(2)
    
    print(f"\n{G}{'='*60}{E}")
    print(f"{B}     ALL TOOLS INSTALLED SUCCESSFULLY!{E}")
    print(f"{G}{'='*60}{E}")

def system_tools_menu():
    """أدوات النظام"""
    while True:
        os.system('clear')
        print(f"{C}{'='*60}{E}")
        print(f"{B}           SYSTEM TOOLS{E}")
        print(f"{C}{'='*60}{E}\n")
        
        print(f"{B}Options:{E}")
        print(f"  {Y}[1] {W}Update system packages")
        print(f"  {Y}[2] {W}Clean package cache")
        print(f"  {Y}[3] {W}Check storage space")
        print(f"  {Y}[4] {W}Check internet connection")
        print(f"  {Y}[5] {W}Fix common issues")
        print(f"  {Y}[6] {W}Backup configuration")
        print(f"  {Y}[7] {W}Remove ADB Tools")
        print(f"  {Y}[8] {W}Setup Web Server for FPHA.sh")
        print(f"  {Y}[0] {W}Back to main menu")
        
        choice = input(f"\n{C}Select option: {W}").strip()
        
        if choice == "0":
            break
        elif choice == "1":
            print(f"\n{Y}[*] Updating packages...{E}")
            os.system("pkg update && pkg upgrade -y")
            input(f"\n{Y}Press Enter to continue...{E}")
        elif choice == "2":
            print(f"\n{Y}[*] Cleaning cache...{E}")
            os.system("pkg clean")
            input(f"\n{Y}Press Enter to continue...{E}")
        elif choice == "3":
            print(f"\n{Y}[*] Storage information:{E}")
            os.system("df -h")
            print(f"\n{Y}[*] Large directories:{E}")
            os.system("du -sh ~/* 2>/dev/null | sort -hr | head -5")
            input(f"\n{Y}Press Enter to continue...{E}")
        elif choice == "4":
            print(f"\n{Y}[*] Testing connection...{E}")
            os.system("ping -c 3 8.8.8.8")
            input(f"\n{Y}Press Enter to continue...{E}")
        elif choice == "5":
            fix_issues()
        elif choice == "6":
            backup_config()
        elif choice == "7":
            run_adb_removal()
        elif choice == "8":
            setup_web_server()
        else:
            print(f"{R}[!] Invalid choice{E}")
            time.sleep(1)

def setup_web_server():
    """إعداد خادم الويب لـ FPHA.sh"""
    print(f"\n{Y}[*] Setting up Web Server for FPHA.sh...{E}")
    
    print(f"{C}[1] Installing Apache2...{E}")
    os.system("pkg install -y apache2 2>/dev/null")
    
    print(f"{C}[2] Installing PHP...{E}")
    os.system("pkg install -y php 2>/dev/null")
    
    print(f"{C}[3] Starting Apache...{E}")
    os.system("apachectl start 2>/dev/null")
    
    # التحقق من التثبيت
    print(f"{C}[4] Checking installation...{E}")
    os.system("which apache2 && echo 'Apache installed successfully' || echo 'Apache installation failed'")
    os.system("which php && echo 'PHP installed successfully' || echo 'PHP installation failed'")
    
    print(f"{C}[5] Testing web server...{E}")
    os.system("curl -s http://localhost > /dev/null && echo 'Web server is running!' || echo 'Web server not running'")
    
    print(f"\n{Y}[*] Web server setup completed.{E}")
    print(f"{C}Note: FPHA.sh requires a web server to host phishing pages.{E}")
    print(f"{C}You can now run FPHA.sh from the tools menu.{E}")
    
    input(f"\n{Y}Press Enter to continue...{E}")

def run_adb_removal():
    """تشغيل أداة إزالة ADB"""
    print(f"\n{Y}[*] Running ADB Removal Tool...{E}")
    tool_dir = TOOLS_DIR / "termux-adb-removal"
    removal_script = tool_dir / "RemoveTools.sh"
    
    if removal_script.exists():
        print(f"{R}[!] WARNING: This will remove ADB tools!{E}")
        print(f"{Y}This action cannot be undone.{E}")
        confirm = input(f"{C}Are you sure you want to continue? (y/n): {W}").lower()
        if confirm == 'y':
            print(f"{Y}[*] Running ADB removal tool...{E}")
            os.system(f"bash {removal_script}")
        else:
            print(f"{G}[*] Operation cancelled.{E}")
    else:
        print(f"{R}[!] ADB Removal Tool not installed.{E}")
        print(f"{Y}[*] Would you like to install it now? (y/n): {E}")
        choice = input().lower()
        if choice == 'y':
            UltimateToolManager.install_tool("23")
            if (tool_dir / "RemoveTools.sh").exists():
                print(f"{Y}[*] Now you can run the removal tool from main menu.{E}")
    
    input(f"\n{Y}Press Enter to continue...{E}")

def fix_issues():
    """إصلاح المشاكل الشائعة"""
    print(f"\n{Y}[*] Fixing common issues...{E}")
    
    fixes = [
        ("Setting up storage", "termux-setup-storage"),
        ("Cleaning temp files", "rm -rf /data/data/com.termux/files/usr/tmp/*"),
        ("Fixing packages", "pkg install --fix-broken -y"),
        ("Updating pip", "pip install --upgrade pip"),
        ("Fixing web server permissions", "chmod 755 /data/data/com.termux/files/usr/share/apache2 2>/dev/null || true")
    ]
    
    for desc, cmd in fixes:
        print(f"{C}[>] {desc}...{E}")
        os.system(cmd)
        time.sleep(1)
    
    print(f"\n{G}[✓] Fixes applied{E}")
    input(f"\n{Y}Press Enter to continue...{E}")

def backup_config():
    """نسخ الإعدادات احتياطياً"""
    print(f"\n{Y}[*] Backing up configuration...{E}")
    
    config = {
        "backup_date": time.strftime("%Y-%m-%d %H:%M:%S"),
        "tools_dir": str(TOOLS_DIR),
        "script_version": "Plus-2025",
        "total_tools": len(UltimateToolManager.TOOLS_DATABASE),
        "phishing_tools": ["FPHA.sh", "Zphisher", "HiddenEye"],
        "wireless_tools": ["WiFi Pumpkin 3"],
        "android_tools": ["HacknDroid", "ADB Toolkit", "APK Mod Tool"],
        "telegram_tools": ["Telegram IP Getter", "Telegram Video Ext PoC"],
        "recon_tools": ["Sn1per", "Nmap", "SARA"],
        "maintenance_tools": ["Termux ADB Removal"]
    }
    
    try:
        with open(CONFIG_FILE, 'w') as f:
            json.dump(config, f, indent=4)
        print(f"{G}[✓] Backup saved to {CONFIG_FILE}{E}")
    except Exception as e:
        print(f"{R}[X] Error: {e}{E}")
    
    input(f"\n{Y}Press Enter to continue...{E}")

def update_script():
    """تحديث السكربت"""
    print(f"\n{Y}[*] Checking for updates...{E}")
    
    # رابط النسخة (يمكن تغييره)
    update_url = "https://raw.githubusercontent.com/example/update/main/hacking_tools_plus.py"
    
    try:
        response = requests.get(update_url, timeout=10)
        if response.status_code == 200:
            with open(SCRIPT_PATH, 'w') as f:
                f.write(response.text)
            
            os.chmod(SCRIPT_PATH, 0o755)
            print(f"{G}[✓] Script updated successfully!{E}")
            print(f"{C}[*] Restarting...{E}")
            time.sleep(2)
            os.execv(sys.executable, [sys.executable, str(SCRIPT_PATH)])
        else:
            print(f"{R}[!] Update server unavailable{E}")
    except Exception as e:
        print(f"{R}[X] Update failed: {e}{E}")
    
    input(f"\n{Y}Press Enter to continue...{E}")

def show_help():
    """عرض المساعدة"""
    os.system('clear')
    print(f"{C}{'='*60}{E}")
    print(f"{B}           HELP & INFORMATION{E}")
    print(f"{C}{'='*60}{E}\n")
    
    print(f"{Y}Command Line Usage:{E}")
    print(f"  {W}python hacking_tools_plus.py --tools    : Open tools menu")
    print(f"  {W}python hacking_tools_plus.py --update   : Update script")
    print(f"  {W}python hacking_tools_plus.py --help     : Show this help")
    print(f"  {W}python hacking_tools_plus.py --adb      : Launch ADB Toolkit")
    print(f"  {W}python hacking_tools_plus.py --remove-adb : Run ADB Removal Tool")
    print(f"  {W}python hacking_tools_plus.py --telegram : Launch Telegram IP Getter")
    print(f"  {W}python hacking_tools_plus.py --video-poc: Launch Telegram Video Ext PoC")
    print(f"  {W}python hacking_tools_plus.py --wifi-pumpkin : Launch WiFi Pumpkin 3")
    print(f"  {W}python hacking_tools_plus.py --hackndroid : Launch HacknDroid")
    print(f"  {W}python hacking_tools_plus.py --sara     : Launch SARA Tool")
    print(f"  {W}python hacking_tools_plus.py --proxy    : Launch Free Proxy Tool")
    print(f"  {W}python hacking_tools_plus.py --sn1per   : Launch Sn1per Scanner")
    print(f"  {W}python hacking_tools_plus.py --fpha     : Launch FPHA.sh Facebook Phishing Tool{E}\n")
    
    print(f"{Y}Available Tools (24 Total):{E}")
    print(f"  {W}• Phishing: FPHA.sh, Zphisher, HiddenEye{E}")
    print(f"  {W}• Wireless: WiFi Pumpkin 3{E}")
    print(f"  {W}• Android: HacknDroid, ADB Toolkit, APK Mod Tool{E}")
    print(f"  {W}• Telegram: Telegram IP Getter, Telegram Video Ext PoC{E}")
    print(f"  {W}• Recon: Sn1per, Nmap, SARA{E}")
    print(f"  {W}• System: Termux ADB Removal{E}")
    print(f"  {W}• And many more...{E}\n")
    
    print(f"{C}{'='*60}{E}")
    input(f"{Y}Press Enter to return...{E}")

def main_menu_plus():
    """القائمة الرئيسية المحسنة"""
    while True:
        show_plus_banner()
        
        try:
            choice = input(f"{C}Select option [0-4]: {W}").strip()
            
            if choice == "1":
                tools_menu()
            elif choice == "2":
                system_tools_menu()
            elif choice == "3":
                update_script()
            elif choice == "4":
                show_help()
            elif choice == "0":
                print(f"\n{G}Thank you for using Ultimate Hacking Toolkit Plus!{E}")
                print(f"{C}Goodbye! 👋{E}")
                time.sleep(1)
                break
            else:
                print(f"{R}[!] Invalid choice. Please select 0-4{E}")
                time.sleep(1)
                
        except KeyboardInterrupt:
            print(f"\n{R}[!] Operation cancelled{E}")
            time.sleep(1)
        except Exception as e:
            print(f"{R}[X] Error: {e}{E}")
            time.sleep(2)

def main():
    """الدالة الرئيسية"""
    # معالجة وسائط سطر الأوامر
    if len(sys.argv) > 1:
        arg = sys.argv[1].lower()
        
        if arg in ["--tools", "-t"]:
            tools_menu()
            return
        elif arg in ["--update", "-u"]:
            update_script()
            return
        elif arg in ["--help", "-h"]:
            show_help()
            return
        elif arg in ["--version", "-v"]:
            print(f"{B}Ultimate Hacking Toolkit 2025 Plus - Enhanced Edition{E}")
            print(f"{C}Version: 4.0 ({len(UltimateToolManager.TOOLS_DATABASE)} Powerful Tools){E}")
            print(f"{Y}Including: FPHA.sh, HacknDroid, WiFi Pumpkin 3, Sn1per, SARA, ADB Tools, Telegram Tools & ADB Removal Tool{E}")
            return
        elif arg in ["--sara", "-s"]:
            print(f"{Y}[*] Opening SARA Tool...{E}")
            tool_dir = TOOLS_DIR / "sara"
            if tool_dir.exists():
                os.system(f"cd {tool_dir} && python sara.py --help")
            else:
                print(f"{R}[!] SARA not installed. Install from main menu.{E}")
            return
        elif arg in ["--adb", "-a"]:
            print(f"{Y}[*] Opening ADB Toolkit...{E}")
            tool_dir = TOOLS_DIR / "adb-toolkit"
            if tool_dir.exists():
                os.system(f"cd {tool_dir} && python adb-toolkit.py")
            else:
                print(f"{R}[!] ADB Toolkit not installed. Install from main menu.{E}")
            return
        elif arg in ["--remove-adb", "--rm-adb", "-ra"]:
            print(f"{Y}[*] Running ADB Removal Tool...{E}")
            run_adb_removal()
            return
        elif arg in ["--proxy", "-p"]:
            print(f"{Y}[*] Opening Free Proxy Tool...{E}")
            tool_dir = TOOLS_DIR / "free-proxy"
            if tool_dir.exists():
                os.system(f"cd {tool_dir} && python3 Free-Proxy.py --help")
            else:
                print(f"{R}[!] Free Proxy not installed. Install from main menu.{E}")
            return
        elif arg in ["--telegram", "-tg"]:
            print(f"{Y}[*] Opening Telegram IP Getter...{E}")
            tool_dir = TOOLS_DIR / "telegram-ip-getter"
            if tool_dir.exists():
                tgi_files = list(tool_dir.glob("*.py"))
                if tgi_files:
                    main_file = tgi_files[0]
                    print(f"{G}[*] Starting Telegram IP Getter...{E}")
                    print(f"{Y}Note: You need Telegram API credentials from https://my.telegram.org{E}")
                    os.system(f"cd {tool_dir} && python3 {main_file.name}")
                else:
                    print(f"{R}[!] Main Python file not found. Install again.{E}")
            else:
                print(f"{R}[!] Telegram IP Getter not installed. Install from main menu.{E}")
            return
        elif arg in ["--video-poc", "-vp"]:
            print(f"{Y}[*] Opening Telegram Video Extension PoC...{E}")
            tool_dir = TOOLS_DIR / "telegram-video-ext-poc"
            if tool_dir.exists():
                poc_files = list(tool_dir.glob("*.py"))
                if poc_files:
                    main_file = poc_files[0]
                    print(f"{G}[*] Starting Telegram Video Extension PoC...{E}")
                    print(f"{Y}Note: This is for educational/authorized testing only!{E}")
                    os.system(f"cd {tool_dir} && python3 {main_file.name}")
                else:
                    print(f"{R}[!] Main Python file not found. Install again.{E}")
            else:
                print(f"{R}[!] Telegram Video Extension PoC not installed. Install from main menu.{E}")
            return
        elif arg in ["--wifi-pumpkin", "--wifipumpkin", "-wp"]:
            print(f"{Y}[*] Opening WiFi Pumpkin 3...{E}")
            tool_dir = TOOLS_DIR / "wifipumpkin3"
            if tool_dir.exists():
                wifipumpkin_files = list(tool_dir.glob("*.py"))
                if wifipumpkin_files:
                    main_file = wifipumpkin_files[0]
                    print(f"{G}[*] Starting WiFi Pumpkin 3...{E}")
                    print(f"{Y}Note: Requires wireless adapter with monitor mode support{E}")
                    print(f"{Y}Note: For educational/authorized testing only!{E}")
                    os.system(f"cd {tool_dir} && python3 {main_file.name}")
                else:
                    print(f"{R}[!] Main Python file not found. Install again.{E}")
            else:
                print(f"{R}[!] WiFi Pumpkin 3 not installed. Install from main menu.{E}")
            return
        elif arg in ["--hackndroid", "-hd"]:
            print(f"{Y}[*] Opening HacknDroid...{E}")
            tool_dir = TOOLS_DIR / "hackndroid"
            if tool_dir.exists():
                hackndroid_files = list(tool_dir.glob("*.py"))
                if hackndroid_files:
                    main_file = hackndroid_files[0]
                    print(f"{G}[*] Starting HacknDroid...{E}")
                    print(f"{Y}Note: Make sure ADB is installed and USB debugging is enabled{E}")
                    print(f"{Y}Note: For educational/authorized testing only!{E}")
                    os.system(f"cd {tool_dir} && python {main_file.name}")
                else:
                    print(f"{R}[!] Main Python file not found. Install again.{E}")
            else:
                print(f"{R}[!] HacknDroid not installed. Install from main menu.{E}")
            return
        elif arg in ["--sn1per", "-sn"]:
            print(f"{Y}[*] Opening Sn1per...{E}")
            tool_dir = TOOLS_DIR / "sn1per"
            if tool_dir.exists():
                sniper_files = list(tool_dir.glob("*.sh"))
                if not sniper_files:
                    sniper_files = list(tool_dir.glob("sniper"))
                
                if sniper_files:
                    main_file = sniper_files[0]
                    print(f"{G}[*] Starting Sn1per...{E}")
                    print(f"{Y}Note: Some features may require root access{E}")
                    print(f"{Y}Note: For educational/authorized testing only!{E}")
                    
                    if main_file.suffix == ".sh":
                        os.system(f"cd {tool_dir} && bash {main_file.name}")
                    else:
                        os.system(f"cd {tool_dir} && ./{main_file.name}")
                else:
                    print(f"{R}[!] Main Sn1per file not found. Install again.{E}")
            else:
                print(f"{R}[!] Sn1per not installed. Install from main menu.{E}")
            return
        elif arg in ["--fpha", "-f"]:
            print(f"{Y}[*] Opening FPHA.sh - Facebook Phishing Attack Tool...{E}")
            tool_dir = TOOLS_DIR / "fpha"
            if tool_dir.exists():
                fpha_script = tool_dir / "fpha.sh"
                if fpha_script.exists():
                    print(f"{G}[*] Starting FPHA.sh...{E}")
                    print(f"{R}[!] LEGAL DISCLAIMER:{E}")
                    print(f"{R}This tool is for EDUCATIONAL PURPOSES ONLY.{E}")
                    print(f"{R}Use only on networks you own or have EXPLICIT PERMISSION to test.{E}")
                    confirm = input(f"\n{C}Do you accept these terms? (y/n): {W}").lower()
                    if confirm == 'y':
                        os.system(f"cd {tool_dir} && bash fpha.sh")
                    else:
                        print(f"{G}[*] Operation cancelled.{E}")
                else:
                    print(f"{R}[!] Main script fpha.sh not found. Install again.{E}")
            else:
                print(f"{R}[!] FPHA.sh not installed. Install from main menu.{E}")
            return
    
    # تشغيل القائمة الرئيسية
    main_menu_plus()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n{R}[!] Script terminated{E}")
        sys.exit(0)
    except Exception as e:
        print(f"{R}[X] Fatal error: {e}{E}")
        sys.exit(1)