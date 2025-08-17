#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
平台专用网页转PDF工具
支持微信公众号、知乎、微博等平台的内容抓取和PDF生成
"""

import os
import sys
import re
import json
import time
import random
import logging
from datetime import datetime
from urllib.parse import urlparse, parse_qs
from typing import Dict, List, Optional, Tuple

import requests
from bs4 import BeautifulSoup

# 导入现有的PDF生成功能
try:
    from web_to_pdf_simple import SimpleWebToPDF
    PDFKIT_AVAILABLE = True
except ImportError:
    PDFKIT_AVAILABLE = False
    print("警告: 无法导入PDF生成模块")

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('platform_web_to_pdf.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

class PlatformWebToPDF:
    """平台专用网页转PDF工具"""
    
    def __init__(self):
        self.pdf_generator = SimpleWebToPDF() if PDFKIT_AVAILABLE else None
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        })
        
    def detect_platform(self, url: str) -> str:
        """检测URL属于哪个平台"""
        domain = urlparse(url).netloc.lower()
        
        if 'mp.weixin.qq.com' in domain:
            return 'wechat'
        elif 'zhihu.com' in domain:
            return 'zhihu'
        elif 'weibo.com' in domain:
            return 'weibo'
        elif 'bilibili.com' in domain:
            return 'bilibili'
        elif 'csdn.net' in domain:
            return 'csdn'
        elif 'juejin.cn' in domain:
            return 'juejin'
        else:
            return 'default'
    
    def handle_wechat(self, url: str) -> Tuple[str, str]:
        """处理微信公众号文章"""
        logger.info(f"正在处理微信公众号文章: {url}")
        
        try:
            response = self.session.get(url, timeout=30)
            response.raise_for_status()
            
            # 处理编码
            if response.encoding == 'ISO-8859-1':
                response.encoding = response.apparent_encoding
            
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # 获取标题
            title_element = soup.find('h1', class_='rich_media_title')
            if not title_element:
                title_element = soup.find('title')
            title = title_element.text.strip() if title_element else "微信公众号文章"
            
            # 获取内容
            content_element = soup.find('div', class_='rich_media_content')
            if not content_element:
                content_element = soup.find('body')
            
            content_html = str(content_element) if content_element else "<p>无法获取内容</p>"
            
            # 构建HTML
            html_content = f"""
            <!DOCTYPE html>
            <html>
            <head>
                <meta charset="UTF-8">
                <title>{title}</title>
                <style>
                    body {{ font-family: 'Microsoft YaHei', Arial, sans-serif; line-height: 1.6; margin: 20px; }}
                    h1 {{ color: #333; border-bottom: 2px solid #007acc; padding-bottom: 10px; }}
                    img {{ max-width: 100%; height: auto; }}
                    .wechat-content {{ background: #fff; padding: 20px; border-radius: 8px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }}
                    .source {{ color: #666; font-size: 14px; margin-top: 20px; padding-top: 10px; border-top: 1px solid #eee; }}
                </style>
            </head>
            <body>
                <div class="wechat-content">
                    <h1>{title}</h1>
                    <div class="content">
                        {content_html}
                    </div>
                    <div class="source">
                        <p>来源: 微信公众号</p>
                        <p>链接: {url}</p>
                        <p>抓取时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
                    </div>
                </div>
            </body>
            </html>
            """
            
            return html_content, title
            
        except Exception as e:
            logger.error(f"处理微信公众号文章失败: {e}")
            return self.handle_default(url)
    
    def handle_zhihu(self, url: str) -> Tuple[str, str]:
        """处理知乎文章/回答"""
        logger.info(f"正在处理知乎内容: {url}")
        
        try:
            response = self.session.get(url, timeout=30)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # 获取标题
            title_element = soup.find('h1', class_='Post-Title')
            if not title_element:
                title_element = soup.find('h1', class_='QuestionHeader-title')
            if not title_element:
                title_element = soup.find('title')
            title = title_element.text.strip() if title_element else "知乎内容"
            
            # 获取内容
            content_element = soup.find('div', class_='Post-RichTextContainer')
            if not content_element:
                content_element = soup.find('div', class_='AnswerItem-content')
            if not content_element:
                content_element = soup.find('body')
            
            content_html = str(content_element) if content_element else "<p>无法获取内容</p>"
            
            # 构建HTML
            html_content = f"""
            <!DOCTYPE html>
            <html>
            <head>
                <meta charset="UTF-8">
                <title>{title}</title>
                <style>
                    body {{ font-family: 'Microsoft YaHei', Arial, sans-serif; line-height: 1.6; margin: 20px; }}
                    h1 {{ color: #333; border-bottom: 2px solid #0084ff; padding-bottom: 10px; }}
                    img {{ max-width: 100%; height: auto; }}
                    .zhihu-content {{ background: #fff; padding: 20px; border-radius: 8px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }}
                    .source {{ color: #666; font-size: 14px; margin-top: 20px; padding-top: 10px; border-top: 1px solid #eee; }}
                </style>
            </head>
            <body>
                <div class="zhihu-content">
                    <h1>{title}</h1>
                    <div class="content">
                        {content_html}
                    </div>
                    <div class="source">
                        <p>来源: 知乎</p>
                        <p>链接: {url}</p>
                        <p>抓取时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
                    </div>
                </div>
            </body>
            </html>
            """
            
            return html_content, title
            
        except Exception as e:
            logger.error(f"处理知乎内容失败: {e}")
            return self.handle_default(url)
    
    def handle_default(self, url: str) -> Tuple[str, str]:
        """默认处理方式"""
        logger.info(f"使用默认方式处理: {url}")
        
        try:
            response = self.session.get(url, timeout=30)
            response.raise_for_status()
            
            # 处理编码
            if response.encoding == 'ISO-8859-1':
                response.encoding = response.apparent_encoding
            if response.encoding.lower() not in ['utf-8', 'utf8']:
                content = response.content.decode(response.encoding, errors='replace')
                content = content.encode('utf-8').decode('utf-8')
            else:
                content = response.text
            
            # 解析HTML
            soup = BeautifulSoup(content, 'html.parser')
            
            # 获取标题
            title = soup.find('title')
            title_text = title.text.strip() if title else "网页内容"
            
            # 获取主要内容
            main_content = soup.find('body') or soup
            
            # 构建HTML
            html_content = f"""
            <!DOCTYPE html>
            <html>
            <head>
                <meta charset="UTF-8">
                <title>{title_text}</title>
                <style>
                    body {{ font-family: 'Microsoft YaHei', Arial, sans-serif; line-height: 1.6; margin: 20px; }}
                    h1 {{ color: #333; border-bottom: 2px solid #007acc; padding-bottom: 10px; }}
                    img {{ max-width: 100%; height: auto; }}
                    .default-content {{ background: #fff; padding: 20px; border-radius: 8px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }}
                    .source {{ color: #666; font-size: 14px; margin-top: 20px; padding-top: 10px; border-top: 1px solid #eee; }}
                </style>
            </head>
            <body>
                <div class="default-content">
                    <h1>{title_text}</h1>
                    <div class="content">
                        {str(main_content)}
                    </div>
                    <div class="source">
                        <p>来源: 网页</p>
                        <p>链接: {url}</p>
                        <p>抓取时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
                    </div>
                </div>
            </body>
            </html>
            """
            
            return html_content, title_text
            
        except Exception as e:
            logger.error(f"默认处理失败: {e}")
            return f"<html><body><h1>处理失败</h1><p>无法处理URL: {url}</p><p>错误: {e}</p></body></html>", "处理失败"
    
    def convert_url_to_pdf(self, url: str, output_dir: str = "platform_outputs") -> Optional[str]:
        """转换URL为PDF"""
        try:
            # 检测平台
            platform = self.detect_platform(url)
            logger.info(f"检测到平台: {platform}")
            
            # 处理内容
            if platform == 'wechat':
                html_content, title = self.handle_wechat(url)
            elif platform == 'zhihu':
                html_content, title = self.handle_zhihu(url)
            else:
                html_content, title = self.handle_default(url)
            
            # 创建输出目录
            os.makedirs(output_dir, exist_ok=True)
            
            # 生成文件名
            safe_title = re.sub(r'[<>:"/\\|?*]', '_', title)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{safe_title}_{timestamp}"
            
            # 保存HTML
            html_path = os.path.join(output_dir, f"{filename}.html")
            with open(html_path, 'w', encoding='utf-8') as f:
                f.write(html_content)
            
            # 生成PDF
            if self.pdf_generator:
                try:
                    pdf_path = os.path.join(output_dir, f"{filename}.pdf")
                    self.pdf_generator.convert_html_to_pdf(html_content, pdf_path)
                    logger.info(f"PDF生成成功: {pdf_path}")
                    return pdf_path
                except Exception as e:
                    logger.warning(f"PDF生成失败，保存为HTML: {e}")
                    return html_path
            else:
                logger.info(f"HTML保存成功: {html_path}")
                return html_path
                
        except Exception as e:
            logger.error(f"转换失败: {e}")
            return None
    
    def batch_convert(self, urls: List[str], output_dir: str = "platform_outputs") -> List[str]:
        """批量转换URL列表"""
        results = []
        
        for i, url in enumerate(urls, 1):
            logger.info(f"处理第 {i}/{len(urls)} 个URL: {url}")
            
            try:
                result = self.convert_url_to_pdf(url, output_dir)
                if result:
                    results.append(result)
                    logger.info(f"✅ 成功: {result}")
                else:
                    logger.error(f"❌ 失败: {url}")
                
                # 添加延迟避免被反爬
                if i < len(urls):
                    delay = random.uniform(2, 5)
                    logger.info(f"等待 {delay:.1f} 秒...")
                    time.sleep(delay)
                    
            except Exception as e:
                logger.error(f"处理URL失败: {url}, 错误: {e}")
        
        return results

def main():
    """主函数"""
    print("=" * 60)
    print("平台专用网页转PDF工具")
    print("支持: 微信公众号、知乎、微博、B站、CSDN、掘金等")
    print("=" * 60)
    
    converter = PlatformWebToPDF()
    
    try:
        while True:
            print("\n请选择操作:")
            print("1. 单个URL转换")
            print("2. 批量URL转换")
            print("3. 从文件读取URL列表")
            print("4. 退出")
            
            choice = input("\n请输入选择 (1-4): ").strip()
            
            if choice == '1':
                url = input("请输入URL: ").strip()
                if url:
                    result = converter.convert_url_to_pdf(url)
                    if result:
                        print(f"✅ 转换成功: {result}")
                    else:
                        print("❌ 转换失败")
            
            elif choice == '2':
                urls = []
                print("请输入URL列表 (输入空行结束):")
                while True:
                    url = input().strip()
                    if not url:
                        break
                    urls.append(url)
                
                if urls:
                    results = converter.batch_convert(urls)
                    print(f"\n✅ 批量转换完成，成功 {len(results)} 个文件")
                    for result in results:
                        print(f"  - {result}")
            
            elif choice == '3':
                file_path = input("请输入URL文件路径: ").strip()
                if os.path.exists(file_path):
                    with open(file_path, 'r', encoding='utf-8') as f:
                        urls = [line.strip() for line in f if line.strip()]
                    
                    if urls:
                        print(f"从文件读取到 {len(urls)} 个URL")
                        results = converter.batch_convert(urls)
                        print(f"\n✅ 批量转换完成，成功 {len(results)} 个文件")
                        for result in results:
                            print(f"  - {result}")
                    else:
                        print("文件为空")
                else:
                    print("文件不存在")
            
            elif choice == '4':
                break
            
            else:
                print("无效选择，请重新输入")
    
    except KeyboardInterrupt:
        print("\n程序被用户中断")
    except Exception as e:
        logger.error(f"程序运行错误: {e}")
    finally:
        print("程序退出")

if __name__ == "__main__":
    main() 