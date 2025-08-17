#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
知乎内容抓取与PDF生成工具 - 快速启动脚本
"""

import os
import sys
import subprocess
import asyncio
from pathlib import Path

def check_python_version():
    """检查Python版本"""
    if sys.version_info < (3, 8):
        print("❌ 需要Python 3.8或更高版本")
        print(f"当前版本: {sys.version}")
        return False
    print(f"✅ Python版本检查通过: {sys.version}")
    return True

def check_dependencies():
    """检查依赖是否安装"""
    required_packages = [
        'playwright',
        'beautifulsoup4', 
        'requests',
        'lxml'
    ]
    
    missing_packages = []
    for package in required_packages:
        try:
            __import__(package.replace('-', '_'))
            print(f"✅ {package} 已安装")
        except ImportError:
            missing_packages.append(package)
            print(f"❌ {package} 未安装")
    
    return missing_packages

def install_dependencies():
    """安装依赖"""
    print("\n🔧 正在安装依赖...")
    try:
        subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'])
        print("✅ 依赖安装完成")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ 依赖安装失败: {e}")
        return False

def install_playwright_browsers():
    """安装Playwright浏览器"""
    print("\n🌐 正在安装Playwright浏览器...")
    try:
        subprocess.check_call([sys.executable, '-m', 'playwright', 'install', 'chromium'])
        print("✅ Playwright浏览器安装完成")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Playwright浏览器安装失败: {e}")
        return False

def check_chrome():
    """检查Chrome浏览器"""
    try:
        # 尝试启动Chrome
        if sys.platform.startswith('win'):
            subprocess.run(['chrome', '--version'], capture_output=True, timeout=5)
        else:
            subprocess.run(['google-chrome', '--version'], capture_output=True, timeout=5)
        print("✅ Chrome浏览器已安装")
        return True
    except (subprocess.TimeoutExpired, FileNotFoundError):
        print("⚠️ Chrome浏览器未找到，但Playwright会自动下载")
        return True

def create_output_directories():
    """创建输出目录"""
    directories = ['zhihu_outputs', 'tools']
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
        print(f"✅ 创建目录: {directory}")

def show_menu():
    """显示主菜单"""
    print("\n" + "=" * 60)
    print("知乎内容抓取与PDF生成工具")
    print("=" * 60)
    print("请选择操作:")
    print("1. 完整功能演示（推荐）")
    print("2. 仅测试PDF生成")
    print("3. 仅测试内容抓取")
    print("4. 完整功能测试")
    print("5. 查看项目文档")
    print("6. 退出")
    print("=" * 60)

def run_demo():
    """运行完整演示"""
    print("\n🚀 启动完整功能演示...")
    try:
        subprocess.run([sys.executable, 'final_demo.py'])
    except KeyboardInterrupt:
        print("\n⏹️ 演示已停止")
    except Exception as e:
        print(f"❌ 演示运行失败: {e}")

def run_pdf_test():
    """运行PDF测试"""
    print("\n📄 启动PDF生成测试...")
    try:
        subprocess.run([sys.executable, 'simple_pdf_test.py'])
    except KeyboardInterrupt:
        print("\n⏹️ 测试已停止")
    except Exception as e:
        print(f"❌ 测试运行失败: {e}")

def run_content_test():
    """运行内容抓取测试"""
    print("\n📝 启动内容抓取测试...")
    try:
        subprocess.run([sys.executable, 'test_content_only.py'])
    except KeyboardInterrupt:
        print("\n⏹️ 测试已停止")
    except Exception as e:
        print(f"❌ 测试运行失败: {e}")

def run_full_test():
    """运行完整功能测试"""
    print("\n🧪 启动完整功能测试...")
    try:
        subprocess.run([sys.executable, 'test_full_pdf.py'])
    except KeyboardInterrupt:
        print("\n⏹️ 测试已停止")
    except Exception as e:
        print(f"❌ 测试运行失败: {e}")

def show_documentation():
    """显示文档信息"""
    print("\n📚 项目文档:")
    print("- README.md: 完整使用说明")
    print("- PROJECT_SUMMARY.md: 项目总结")
    print("- requirements.txt: 依赖列表")
    print("\n💡 快速开始:")
    print("1. 运行 'python final_demo.py' 开始完整演示")
    print("2. 运行 'python simple_pdf_test.py' 测试PDF生成")
    print("3. 查看 README.md 了解详细使用方法")

def main():
    """主函数"""
    print("🔍 系统检查...")
    
    # 检查Python版本
    if not check_python_version():
        return
    
    # 检查依赖
    missing_packages = check_dependencies()
    if missing_packages:
        print(f"\n⚠️ 缺少依赖包: {', '.join(missing_packages)}")
        choice = input("是否自动安装依赖? (y/n): ").lower().strip()
        if choice == 'y':
            if not install_dependencies():
                print("❌ 依赖安装失败，请手动安装")
                return
        else:
            print("❌ 请先安装依赖包")
            return
    
    # 安装Playwright浏览器
    if not install_playwright_browsers():
        print("❌ Playwright浏览器安装失败")
        return
    
    # 检查Chrome
    check_chrome()
    
    # 创建输出目录
    create_output_directories()
    
    print("\n✅ 系统检查完成，所有依赖已就绪！")
    
    # 主菜单循环
    while True:
        show_menu()
        try:
            choice = input("请输入选择 (1-6): ").strip()
            
            if choice == '1':
                run_demo()
            elif choice == '2':
                run_pdf_test()
            elif choice == '3':
                run_content_test()
            elif choice == '4':
                run_full_test()
            elif choice == '5':
                show_documentation()
            elif choice == '6':
                print("👋 再见！")
                break
            else:
                print("❌ 无效选择，请输入1-6")
                
        except KeyboardInterrupt:
            print("\n👋 再见！")
            break
        except Exception as e:
            print(f"❌ 发生错误: {e}")

if __name__ == "__main__":
    # 设置编码
    if sys.platform.startswith('win'):
        sys.stdout.reconfigure(encoding='utf-8')
    
    main() 