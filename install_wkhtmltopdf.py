#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
安装wkhtmltopdf可执行文件
"""

import os
import sys
import platform
import subprocess
import zipfile
import requests
from pathlib import Path

def download_file(url, filename):
    """下载文件"""
    print(f"正在下载 {filename}...")
    response = requests.get(url, stream=True)
    response.raise_for_status()
    
    with open(filename, 'wb') as f:
        for chunk in response.iter_content(chunk_size=8192):
            f.write(chunk)
    print(f"下载完成: {filename}")

def extract_zip(zip_path, extract_to):
    """解压zip文件"""
    print(f"正在解压 {zip_path}...")
    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        zip_ref.extractall(extract_to)
    print(f"解压完成到: {extract_to}")

def install_wkhtmltopdf():
    """安装wkhtmltopdf"""
    print("=" * 50)
    print("安装wkhtmltopdf可执行文件")
    print("=" * 50)
    
    # 检测系统架构
    system = platform.system().lower()
    machine = platform.machine().lower()
    
    print(f"检测到系统: {system} {machine}")
    
    # 创建安装目录
    install_dir = Path("tools/wkhtmltopdf")
    install_dir.mkdir(parents=True, exist_ok=True)
    
    # 根据系统选择下载链接
    if system == "windows":
        if "64" in machine or "x86_64" in machine:
            url = "https://github.com/wkhtmltopdf/packaging/releases/download/0.12.6-1/wkhtmltox-0.12.6-1.msvc2015-win64.exe"
            filename = "wkhtmltopdf_installer.exe"
        else:
            url = "https://github.com/wkhtmltopdf/packaging/releases/download/0.12.6-1/wkhtmltox-0.12.6-1.msvc2015-win32.exe"
            filename = "wkhtmltopdf_installer.exe"
    else:
        print("暂不支持非Windows系统")
        return False
    
    try:
        # 下载安装程序
        download_file(url, filename)
        
        print(f"\n请手动运行安装程序: {filename}")
        print("安装完成后，请将wkhtmltopdf.exe的路径添加到系统PATH中")
        print("或者将wkhtmltopdf.exe复制到当前目录的tools/wkhtmltopdf/文件夹中")
        
        # 尝试查找已安装的wkhtmltopdf
        print("\n检查系统PATH中的wkhtmltopdf...")
        try:
            result = subprocess.run(['wkhtmltopdf', '--version'], 
                                  capture_output=True, text=True, timeout=10)
            if result.returncode == 0:
                print("✅ 找到系统安装的wkhtmltopdf:")
                print(result.stdout.strip())
                return True
        except (subprocess.TimeoutExpired, FileNotFoundError):
            print("❌ 未找到系统安装的wkhtmltopdf")
        
        return False
        
    except Exception as e:
        print(f"❌ 安装失败: {e}")
        return False

def test_wkhtmltopdf():
    """测试wkhtmltopdf是否可用"""
    print("\n" + "=" * 50)
    print("测试wkhtmltopdf")
    print("=" * 50)
    
    # 创建测试HTML
    test_html = """
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <title>测试页面</title>
    </head>
    <body>
        <h1>wkhtmltopdf测试</h1>
        <p>这是一个测试页面，用于验证wkhtmltopdf是否正常工作。</p>
        <p>如果能看到这个PDF文件，说明安装成功！</p>
    </body>
    </html>
    """
    
    with open("test_wkhtmltopdf.html", "w", encoding="utf-8") as f:
        f.write(test_html)
    
    try:
        # 尝试生成PDF
        cmd = ["wkhtmltopdf", "test_wkhtmltopdf.html", "test_wkhtmltopdf.pdf"]
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
        
        if result.returncode == 0 and os.path.exists("test_wkhtmltopdf.pdf"):
            print("✅ wkhtmltopdf测试成功！")
            print(f"生成的PDF文件: test_wkhtmltopdf.pdf")
            print(f"文件大小: {os.path.getsize('test_wkhtmltopdf.pdf')} 字节")
            return True
        else:
            print("❌ wkhtmltopdf测试失败")
            print(f"错误输出: {result.stderr}")
            return False
            
    except Exception as e:
        print(f"❌ 测试过程中出错: {e}")
        return False

if __name__ == "__main__":
    # 安装wkhtmltopdf
    if install_wkhtmltopdf():
        # 测试安装
        test_wkhtmltopdf()
    else:
        print("\n请手动安装wkhtmltopdf后重新运行此脚本进行测试") 