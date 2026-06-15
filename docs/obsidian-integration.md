# Obsidian 笔记连接说明

本仓库通过 [`mcp-obsidian`](https://github.com/MarkusPfundstein/mcp-obsidian) MCP 服务器，把 Claude 和你的 Obsidian 笔记库（vault）连接起来。连接后 Claude 可以搜索、读取、创建和修改你的笔记。

## 工作原理

```
Claude  ──>  mcp-obsidian (MCP 服务器)  ──>  Obsidian Local REST API 插件  ──>  你的笔记库
```

配置写在仓库根目录的 `.mcp.json` 里：

```json
"obsidian": {
  "command": "uvx",
  "args": ["mcp-obsidian"],
  "env": {
    "OBSIDIAN_API_KEY": "${OBSIDIAN_API_KEY}",
    "OBSIDIAN_HOST": "${OBSIDIAN_HOST:-https://127.0.0.1:27124}"
  }
}
```

## 配置步骤

### 1. 在 Obsidian 中安装 Local REST API 插件

1. 打开 Obsidian → 设置 → 第三方插件（Community plugins）。
2. 关闭“安全模式”，浏览并搜索 **Local REST API**，安装并启用。
3. 进入该插件设置页，复制生成的 **API Key**。
4. 记下监听地址，默认是：
   - HTTPS：`https://127.0.0.1:27124`（推荐）
   - HTTP：`http://127.0.0.1:27123`

> 保持 Obsidian 处于打开状态，MCP 服务器才能访问笔记库。

### 2. 安装运行依赖

`uvx` 来自 [uv](https://github.com/astral-sh/uv)（Python 工具链）。如未安装：

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

首次运行时 `uvx` 会自动下载并缓存 `mcp-obsidian`，无需手动安装。

### 3. 设置环境变量

把插件里的 API Key 提供给 MCP 服务器：

```bash
export OBSIDIAN_API_KEY="你的_API_Key"
# 如使用非默认地址（例如 HTTP 端口），再设置：
export OBSIDIAN_HOST="http://127.0.0.1:27123"
```

在 Claude Code 网页版环境中，请把 `OBSIDIAN_API_KEY` 添加到环境的环境变量/密钥配置中。

### 4. 验证连接

重新加载 MCP 服务器后，Claude 应能调用以 `mcp__obsidian__` 开头的工具。可以直接说：

> 列出我 Obsidian 笔记库里的文件

## 可用能力

`mcp-obsidian` 提供的工具大致包括：

- 列出笔记库中的文件与目录
- 读取某个笔记的内容
- 全文 / 关键字搜索笔记
- 追加内容到笔记
- 创建或覆盖笔记
- 读取“当前正在编辑”的笔记

## 安全提示

- API Key 等同于对整个笔记库的读写权限，**不要**把它提交进 Git，请只通过环境变量提供。
- Local REST API 默认只监听本机（`127.0.0.1`），请勿在未加保护的情况下暴露到公网。
