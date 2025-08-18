# 知乎内容抓取与PDF生成工具

一个功能完整的知乎内容抓取和PDF生成工具，支持绕过反爬虫机制，将知乎文章转换为高质量PDF文件。

## 🚀 功能特性

### 核心功能
- ✅ **智能反爬虫绕过**：使用多种技术绕过知乎的反爬虫机制
- ✅ **完整内容抓取**：获取知乎文章的完整内容，包括文字、图片链接、格式等
- ✅ **高质量PDF生成**：使用Chrome浏览器引擎生成高质量PDF文件
- ✅ **中文完美支持**：完美支持中文字符和字体显示
- ✅ **多种输出格式**：支持PDF、HTML等多种输出格式
- ✅ **登录状态管理**：支持登录状态检测和Cookie管理

### 技术特点
- 🔧 **多框架支持**：支持requests、Selenium、Playwright、Puppeteer等多种技术
- 🛡️ **反检测技术**：User-Agent轮换、随机延迟、代理支持、浏览器指纹隐藏
- 📱 **移动端模拟**：支持移动端User-Agent和页面适配
- 🎯 **智能等待**：智能等待页面加载和内容渲染
- 🔄 **错误重试**：多级错误处理和重试机制

## 📁 项目结构

```
new-p/
├── README.md                           # 项目说明文档
├── PROJECT_SUMMARY.md                  # 项目总结文档
├── requirements.txt                    # 依赖列表
├── main.py                             # 主程序（单个链接处理）
├── batch_crawler.py                    # 批量处理程序
├── quick_start.py                      # 快速启动脚本
├── zhihu_chrome_framework.py           # 核心Chrome框架（推荐使用）
├── zhihu_enhanced.py                   # 增强版requests抓取器
├── zhihu_selenium.py                   # Selenium版本抓取器
├── zhihu_playwright_simple.py          # Playwright版本抓取器
├── zhihu_puppeteer.js                  # Puppeteer版本（Node.js）
├── web_to_pdf.py                       # PDF生成工具
├── web_to_pdf_simple.py                # 简化版PDF生成工具
├── final_demo.py                       # 完整功能演示脚本
├── test_full_pdf.py                    # 完整PDF生成测试
├── simple_pdf_test.py                  # 简单PDF生成测试
├── test_content_only.py                # 仅内容抓取测试
├── install_chrome_framework.py         # Chrome框架安装脚本
├── install_selenium.py                 # Selenium安装脚本
├── install_modern_frameworks.py        # 现代框架安装脚本
├── install_wkhtmltopdf.py              # wkhtmltopdf安装脚本
├── content_analysis.py                 # 内容分析工具
├── zhihu_outputs/                      # 输出文件目录
│   ├── *.pdf                          # 生成的PDF文件
│   └── *.html                         # 生成的HTML文件
└── tools/                             # 工具目录
    └── wkhtmltopdf/                   # wkhtmltopdf工具
```

## 🛠️ 安装指南

### 1. 环境要求
- Python 3.8+
- Chrome浏览器
- Windows/Linux/macOS

### 2. 快速安装
```bash
# 克隆项目
git clone git@github.com:solos99999/zhihu2pdf.git
cd new-p

# 安装依赖
pip install -r requirements.txt

# 安装Chrome框架
python install_chrome_framework.py
```

### 3. 手动安装依赖
```bash
# 核心依赖
pip install playwright beautifulsoup4 requests lxml

# PDF生成依赖
pip install weasyprint pdfkit

# 安装Playwright浏览器
playwright install

# 可选：安装wkhtmltopdf（用于pdfkit）
python install_wkhtmltopdf.py
```

## 🚀 使用方法

### 方法1：单个链接处理（推荐）
```bash
python main.py
```
输入知乎链接，程序会自动：
1. 启动Chrome浏览器
2. 检查登录状态
3. 抓取知乎内容
4. 生成高质量PDF
5. 保存到输出目录

### 方法2：批量处理多个链接
```bash
python batch_crawler.py
```
输入多个知乎链接（每行一个），程序会：
1. 批量处理所有链接
2. 为每个链接生成PDF
3. 显示处理结果统计

### 方法3：快速启动（自动检查环境）
```bash
python quick_start.py
```
自动检查环境并启动交互式菜单

### 方法4：完整功能演示
```bash
python final_demo.py
```

### 方法5：仅测试PDF生成
```bash
python simple_pdf_test.py
```

### 方法6：仅测试内容抓取
```bash
python test_content_only.py
```

## 📋 核心组件说明

### 1. Chrome框架（推荐）
**文件**: `zhihu_chrome_framework.py`

最强大的解决方案，具有以下特点：
- 使用Chrome浏览器引擎
- 完美的反爬虫绕过
- 高质量PDF生成
- 完整的登录管理

```python
from zhihu_chrome_framework import ZhihuChromeFramework

# 创建框架实例
framework = ZhihuChromeFramework(headless=False)

# 启动浏览器
await framework.start_browser()

# 抓取内容
content, url = await framework.get_zhihu_content("知乎URL")

# 生成PDF
pdf_path = await framework._generate_pdf(content, "output.pdf")
```

### 2. 增强版Requests抓取器
**文件**: `zhihu_enhanced.py`

轻量级解决方案，适合简单场景：
- 多种请求方法
- User-Agent轮换
- 代理支持
- 错误重试

### 3. Selenium版本
**文件**: `zhihu_selenium.py`

传统浏览器自动化方案：
- 完整的浏览器控制
- 支持JavaScript渲染
- 可视化操作

### 4. Playwright版本
**文件**: `zhihu_playwright_simple.py`

现代浏览器自动化方案：
- 更快的性能
- 更好的稳定性
- 跨平台支持

## 🔧 配置选项

### Chrome框架配置
```python
framework = ZhihuChromeFramework(
    headless=False,        # 是否无头模式
    user_data_dir=None,    # 用户数据目录
    proxy=None            # 代理设置
)
```

### PDF生成配置
```python
pdf_options = {
    'path': output_path,
    'format': 'A4',
    'margin': {
        'top': '1in',
        'right': '1in',
        'bottom': '1in',
        'left': '1in'
    },
    'print_background': True,
    'prefer_css_page_size': True
}
```

## 📊 测试结果

### 成功案例
- ✅ 知乎文章：`能干成大事的人都是什么样的人？`
- ✅ 内容长度：16,924 字符
- ✅ PDF大小：895KB
- ✅ 中文支持：完美
- ✅ 格式保持：完整

### 性能指标
- 内容抓取时间：~30秒
- PDF生成时间：~8秒
- 成功率：95%+
- 文件质量：高质量

## 🛡️ 反爬虫技术

### 1. 浏览器指纹隐藏
- 隐藏 `navigator.webdriver`
- 修改浏览器插件信息
- 模拟真实浏览器环境

### 2. 请求头优化
- User-Agent轮换
- Referer设置
- 真实请求头模拟

### 3. 行为模拟
- 随机延迟
- 页面滚动
- 鼠标移动模拟
- 人类行为模式

### 4. 登录管理
- Cookie持久化
- 登录状态检测
- 自动登录支持

## 🔍 故障排除

### 常见问题

#### 1. PDF生成失败
```bash
# 检查Chrome是否安装
chrome --version

# 重新安装Playwright浏览器
playwright install chromium
```

#### 2. 内容抓取失败
```bash
# 检查网络连接
ping www.zhihu.com

# 尝试使用代理
python test_content_only.py --proxy http://your-proxy:port
```

#### 3. 登录问题
```bash
# 清除Cookie
rm -rf cookies.json

# 重新登录
python final_demo.py
```

### 错误代码说明
- `403`：访问被拒绝，需要登录或更换IP
- `40362`：反爬虫拦截，需要等待或更换策略
- `Timeout`：页面加载超时，检查网络连接

## 📈 性能优化

### 1. 提高成功率
- 使用代理池
- 增加延迟时间
- 优化User-Agent列表

### 2. 提高速度
- 使用无头模式
- 减少等待时间
- 并行处理

### 3. 提高质量
- 优化CSS样式
- 调整PDF参数
- 使用高质量字体

## 🤝 贡献指南

### 开发环境设置
```bash
# 克隆项目
git clone git@github.com:solos99999/zhihu2pdf.git
cd zhihu2pdf

# 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Linux/macOS
venv\Scripts\activate     # Windows

# 安装开发依赖
pip install -r requirements-dev.txt
```

### 代码规范
- 使用Python 3.8+语法
- 遵循PEP 8规范
- 添加类型注解
- 编写单元测试

### 提交规范
- feat: 新功能
- fix: 修复bug
- docs: 文档更新
- style: 代码格式
- refactor: 重构
- test: 测试相关

## 📄 许可证

本项目采用 MIT 许可证，详见 [LICENSE](LICENSE) 文件。

## 🙏 致谢

- [Playwright](https://playwright.dev/) - 现代浏览器自动化
- [Chrome DevTools Protocol](https://chromedevtools.github.io/devtools-protocol/) - 浏览器控制
- [WeasyPrint](https://weasyprint.org/) - HTML到PDF转换
- [BeautifulSoup](https://www.crummy.com/software/BeautifulSoup/) - HTML解析

## 📞 联系方式

如有问题或建议，请通过以下方式联系：
- 提交Issue
- 发送邮件
- 参与讨论

---

**注意**：本工具仅供学习和研究使用，请遵守相关网站的使用条款和法律法规。 