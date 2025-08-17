#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Selenium安装脚本
自动安装Selenium和相关依赖
"""

import os
import sys
import subprocess
import platform
import urllib.request
import zipfile
import tarfile
import shutil
from pathlib import Path

def run_command(command, description=""):
    """运行命令"""
    print(f"正在{description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description}成功")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description}失败: {e}")
        print(f"错误输出: {e.stderr}")
        return False

def check_python_version():
    """检查Python版本"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 7):
        print("❌ 需要Python 3.7或更高版本")
        return False
    print(f"✅ Python版本: {version.major}.{version.minor}.{version.micro}")
    return True

def install_pip_packages():
    """安装pip包"""
    packages = [
        "selenium",
        "requests",
        "beautifulsoup4",
        "lxml"
    ]
    
    for package in packages:
        if not run_command(f"pip install {package}", f"安装{package}"):
            return False
    return True

def download_chromedriver():
    """下载ChromeDriver"""
    system = platform.system().lower()
    machine = platform.machine().lower()
    
    # 确定ChromeDriver版本和下载URL
    if system == "windows":
        if "64" in machine or "x86_64" in machine:
            driver_name = "chromedriver_win32.zip"
        else:
            driver_name = "chromedriver_win32.zip"
    elif system == "darwin":  # macOS
        if "arm" in machine or "aarch64" in machine:
            driver_name = "chromedriver_mac_arm64.zip"
        else:
            driver_name = "chromedriver_mac64.zip"
    else:  # Linux
        if "64" in machine or "x86_64" in machine:
            driver_name = "chromedriver_linux64.zip"
        else:
            driver_name = "chromedriver_linux64.zip"
    
    # 使用最新的稳定版本
    version = "120.0.6099.109"
    url = f"https://chromedriver.storage.googleapis.com/{version}/{driver_name}"
    
    print(f"正在下载ChromeDriver: {driver_name}")
    
    try:
        # 下载文件
        urllib.request.urlretrieve(url, driver_name)
        print("✅ ChromeDriver下载成功")
        
        # 解压文件
        if driver_name.endswith('.zip'):
            with zipfile.ZipFile(driver_name, 'r') as zip_ref:
                zip_ref.extractall('.')
        elif driver_name.endswith('.tar.gz'):
            with tarfile.open(driver_name, 'r:gz') as tar_ref:
                tar_ref.extractall('.')
        
        # 设置执行权限（Linux/macOS）
        if system != "windows":
            os.chmod("chromedriver", 0o755)
        
        # 清理下载文件
        os.remove(driver_name)
        
        print("✅ ChromeDriver安装完成")
        return True
        
    except Exception as e:
        print(f"❌ ChromeDriver下载失败: {e}")
        return False

def check_chrome_browser():
    """检查Chrome浏览器"""
    system = platform.system().lower()
    
    chrome_paths = {
        "windows": [
            r"C:\Program Files\Google\Chrome\Application\chrome.exe",
            r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"
        ],
        "darwin": [
            "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
        ],
        "linux": [
            "/usr/bin/google-chrome",
            "/usr/bin/chromium-browser",
            "/usr/bin/chromium"
        ]
    }
    
    paths = chrome_paths.get(system, [])
    
    for path in paths:
        if os.path.exists(path):
            print(f"✅ 找到Chrome浏览器: {path}")
            return True
    
    print("❌ 未找到Chrome浏览器")
    print("请安装Chrome浏览器:")
    if system == "windows":
        print("  https://www.google.com/chrome/")
    elif system == "darwin":
        print("  brew install --cask google-chrome")
    else:
        print("  sudo apt-get install google-chrome-stable")
    
    return False

def test_selenium():
    """测试Selenium安装"""
    print("正在测试Selenium...")
    
    test_code = '''
import sys
try:
    from selenium import webdriver
    from selenium.webdriver.chrome.options import Options
    
    print("✅ Selenium导入成功")
    
    # 测试WebDriver
    chrome_options = Options()
    chrome_options.add_argument('--headless')
    chrome_options.add_argument('--no-sandbox')
    chrome_options.add_argument('--disable-dev-shm-usage')
    
    driver = webdriver.Chrome(options=chrome_options)
    driver.get("https://www.google.com")
    print("✅ WebDriver测试成功")
    driver.quit()
    
except ImportError as e:
    print(f"❌ Selenium导入失败: {e}")
    sys.exit(1)
except Exception as e:
    print(f"❌ WebDriver测试失败: {e}")
    sys.exit(1)
'''
    
    try:
        result = subprocess.run([sys.executable, '-c', test_code], 
                              capture_output=True, text=True, timeout=30)
        print(result.stdout)
        if result.returncode == 0:
            print("✅ Selenium测试通过")
            return True
        else:
            print(f"❌ Selenium测试失败: {result.stderr}")
            return False
    except subprocess.TimeoutExpired:
        print("❌ Selenium测试超时")
        return False
    except Exception as e:
        print(f"❌ Selenium测试异常: {e}")
        return False

def main():
    """主函数"""
    print("=" * 60)
    print("Selenium安装脚本")
    print("=" * 60)
    
    # 检查Python版本
    if not check_python_version():
        return
    
    print("\n步骤1: 检查Chrome浏览器")
    if not check_chrome_browser():
        print("\n请先安装Chrome浏览器，然后重新运行此脚本")
        return
    
    print("\n步骤2: 安装Python包")
    if not install_pip_packages():
        print("\nPython包安装失败")
        return
    
    print("\n步骤3: 下载ChromeDriver")
    if not download_chromedriver():
        print("\nChromeDriver下载失败")
        return
    
    print("\n步骤4: 测试Selenium")
    if not test_selenium():
        print("\nSelenium测试失败")
        return
    
    print("\n" + "=" * 60)
    print("✅ 安装完成！")
    print("现在可以运行 zhihu_selenium.py 了")
    print("=" * 60)

if __name__ == "__main__":
    main() 