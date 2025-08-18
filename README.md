# 知乎页面转PDF工具

一个基于Chrome浏览器的知乎内容抓取与PDF生成工具，支持将知乎页面内容转换为高质量的PDF文件。

## 功能特点

- ✅ **智能内容抓取** - 自动识别和提取知乎页面内容
- ✅ **高质量PDF生成** - 使用Chrome浏览器引擎生成PDF
- ✅ **反爬虫绕过** - 模拟真实浏览器行为，绕过反爬虫机制
- ✅ **登录状态管理** - 支持Cookie保存和加载
- ✅ **双重输出** - 同时生成HTML和PDF文件
- ✅ **中文完美支持** - 完美支持中文字符和字体
- ✅ **样式保持** - 保持原始页面的样式和布局

## 项目结构

```
zhihu2pdf/
├── main.py                          # 主程序入口
├── zhihu_chrome_framework.py        # 核心框架
├── install_chrome_framework.py      # 安装脚本
├── verify_installation.py           # 安装验证脚本
├── test_pdf_generation.py           # PDF生成测试
├── test_real_zhihu.py               # 真实页面测试
├── requirements.txt                 # 依赖列表
├── README.md                        # 项目说明
├── .gitignore                       # Git忽略文件
├── zhihu_cookies.json              # Cookie文件（自动生成）
├── chrome_user_data/               # Chrome用户数据目录
└── zhihu_outputs/                  # 输出文件目录
    ├── *.html                      # HTML文件
    └── *.pdf                       # PDF文件
```

## 快速开始

### 1. 安装依赖

```bash
# 运行自动安装脚本
python install_chrome_framework.py

# 或手动安装
pip install -r requirements.txt
playwright install
```

### 2. 验证安装

```bash
python verify_installation.py
```

### 3. 使用主程序

```bash
python main.py
```

然后输入知乎链接即可开始抓取和转换。

## 使用方法

### 基本使用

1. **运行主程序**：
   ```bash
   python main.py
   ```

2. **输入知乎链接**：
   ```
   请输入知乎链接: https://www.zhihu.com/question/123456
   ```

3. **完成登录**（如需要）：
   - 程序会自动打开浏览器
   - 在浏览器中完成登录
   - 按回车继续

4. **等待处理完成**：
   - 程序会自动抓取内容
   - 生成HTML和PDF文件
   - 显示文件路径和大小

### 测试功能

```bash
# 测试PDF生成功能
python test_pdf_generation.py

# 测试真实知乎页面
python test_real_zhihu.py
```

## 技术原理

### 内容抓取
- 使用Playwright控制Chrome浏览器
- 智能滚动页面加载所有内容
- 多种CSS选择器确保内容提取
- 反爬虫检测和绕过机制

### PDF生成
- 使用Chrome浏览器的PDF打印功能
- 保持原始样式和布局
- 支持中文、图片、表格等元素
- A4纸张格式，20mm边距

### 反检测策略
- 隐藏webdriver属性
- 模拟真实浏览器环境
- 随机等待和重试机制
- Cookie管理和会话保持

## 依赖说明

### 核心依赖
- `playwright` - 浏览器自动化框架
- `beautifulsoup4` - HTML解析库
- `requests` - HTTP请求库
- `lxml` - XML/HTML解析器

### 可选依赖
- `weasyprint` - PDF生成库（Windows上可能有依赖问题）

## 输出文件

### HTML文件
- 位置：`zhihu_outputs/知乎_标题_时间戳.html`
- 特点：完整样式，可直接在浏览器中查看
- 大小：通常20-50KB

### PDF文件
- 位置：`zhihu_outputs/知乎_标题_时间戳.pdf`
- 特点：高质量渲染，适合打印和分享
- 大小：通常500KB-5MB

## 注意事项

### 使用建议
- **登录状态**：建议保持登录状态以获得最佳抓取效果
- **访问频率**：避免过于频繁的访问，遵守网站使用条款
- **内容用途**：仅用于个人学习和研究，遵守版权法律

### 系统要求
- Python 3.7+
- Chrome浏览器
- Windows/macOS/Linux

### 常见问题
1. **PDF生成失败**：在Windows上weasyprint可能有依赖问题，但Chrome PDF功能正常
2. **内容抓取失败**：可能是页面结构变化，程序会自动重试
3. **登录问题**：确保在浏览器中正确完成登录

## 开发说明

### 项目特点
- 模块化设计，易于扩展
- 完善的错误处理机制
- 详细的调试信息输出
- 支持多种知乎页面类型

### 扩展功能
- 支持批量处理
- 自定义输出格式
- 内容过滤和清理
- 多种PDF样式模板

## 许可证

本项目仅供学习和研究使用，请遵守相关法律法规和网站使用条款。

## 更新日志

### v2.0.0
- ✅ 完善PDF生成功能
- ✅ 同时生成HTML和PDF文件
- ✅ 改进反爬虫策略
- ✅ 优化项目结构

### v1.0.0
- ✅ 基础内容抓取功能
- ✅ Chrome浏览器自动化
- ✅ 登录状态管理
- ✅ HTML文件生成 