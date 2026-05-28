# MCP-A2A 网络仿真系统 Demo

基于 MCP (Model Context Protocol) 和 A2A (Agent to Agent) 协议的智能体网络仿真平台，支持在模拟网络中部署和调度多个 AI 智能体。

## 项目简介

本项目实现了一个多智能体网络仿真系统，通过 Mininet + Docker 容器化技术模拟真实网络环境。系统包含：

- **Host Agent**: 主控智能体，负责任务分发和智能路由
- **Arithmetic Agent**: 算术服务智能体，提供数值计算能力
- **Website Builder Agent**: 网站构建智能体

支持多种网络拓扑（星型、级联、混合、故障切换等），可观测智能体间的通信延迟、网络日志等指标。

## 技术栈

### 核心依赖

| 技术 | 版本 | 说明 |
|------|------|------|
| Python | >=3.11 | 运行时环境 |
| google-adk | >=1.7.0 | Google Agent 开发套件 |
| a2a-sdk | >=0.2.15 | A2A 协议客户端 |
| mcp | >=1.12.0 | Model Context Protocol |
| litellm | >=1.83.3 | 多模型统一接口 |
| networkx | >=3.6.1 | 网络拓扑图分析 |

### 网络仿真

| 技术 | 说明 |
|------|------|
| Mininet | 网络仿真框架 |
| containernet | Docker 容器化网络仿真 |
| Open vSwitch | 软件定义网络交换机 |

### 可视化

| 技术 | 说明 |
|------|------|
| matplotlib | 拓扑可视化 |
| graphviz | 图形渲染 |

## 目录结构

```
network/
├── agents/                          # AI 智能体模块
│   ├── host_agent/                 # 主控智能体（Orchestrator）
│   │   ├── __init__.py
│   │   ├── __main__.py            # 入口文件
│   │   ├── agent.py               # 智能体实现
│   │   ├── agent_executor.py     # 执行器
│   │   ├── description.txt       # 描述文件
│   │   ├── instructions.txt     # 指令配置
│   │   └── .env                # 环境变量
│   ├── arithmetic_agent/          # 算术智能体
│   │   ├── __init__.py
│   │   ├── __main__.py
│   │   ├── agent.py
│   │   ├── agent_executor.py
│   │   ├── description.txt
│   │   ├── instructions.txt
│   │   ├── mcp/
│   │   │   └── mcp_config.json
│   │   └── .env
│   └── website_builder_simple/     # 网站构建智能体
│       ├── __init__.py
│       ├── __main__.py
│       ├── agent.py
│       ├── agent_executor.py
│       ├── description.txt
│       └── instructions.txt
│
├── mcp/                           # MCP 服务器
│   └── servers/
│       ├── arithmetic_server/       # 算术服务
│       │   └── arithmetic_server.py
│       └── terminal_server/         # 终端服务
│           └── terminal_server.py
│
├── utilities/                     # 工具模块
│   ├── a2a/                    # A2A 协议工具
│   │   ├── agent_connect.py      # A2A 连接器
│   │   ├── agent_discovery.py  # 智能体发现
│   │   └── agent_registry.json # 智能体注册表
│   ├── mcp/                    # MCP 工具
│   │   ├── mcp_connect.py     # MCP 连接器
│   │   ├── mcp_discovery.py # MCP 发现
│   │   └── mcp_config.json  # MCP 配置
│   └── common/                  # 公共工具
│       ├── file_loader.py     # 文件加载器
│       └── network_logger.py # 网络日志记录
│
├── app/                         # 应用模块
│   └── cmd/                    # 命令行客户端
│       ├── __init__.py
│       ├── cmd.py             # 客户端实现
│       └── README.md
│
├── topo_visualizer.py           # 拓扑可视化脚本
├── mcp_topo_sim.py          # 网络仿真主脚本
├── pyproject.toml            # 项目配置
├── Dockerfile              # Docker 镜像配置
└── docker-compose.yml       # 容器编排配置
```

## 网络拓扑

项目支持以下网络拓扑类型：

### 1. 星型拓扑 (Star Topology)
所有节点直接连接到中心交换机 s1，简单拓扑结构。

### 2. 级联拓扑 (Cascaded Topology)
双层交换机结构客户端和主机连接 s1，算术服务连接 s2。

### 3. 复杂混合拓扑 (Complex Hybrid)
三层架构：核心层、接入层、数据中心。

### 4. 故障切换拓扑 (Failover Topology)
基于 STP 的自动故障切换，支持主备路径切换。

### 5. ECMP 多路径拓扑
支持等价多路径路由和自动路径切换。

### 6. 策略路由拓扑
基于策略路由的故障切换机制。

## 环境配置

### 本地开发环境

```bash
# 创建虚拟环境
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# 或
.venv\Scripts\activate    # Windows

# 安装依赖
pip install -e .

# 配置环境变量
cp .env.example .env
# 编辑 .env 文件，填入 API Keys
```

### Docker 环境

```bash
# 构建镜像
docker build -t mcp-a2a-master .

# 启动所有服务
docker-compose up -d

# 查看服务状态
docker-compose ps

# 查看日志
docker-compose logs -f
```

### Mininet 仿真环境

```bash
# 确保已安装 containernet
pip install containernet

# 运行网络仿真
sudo python mcp_topo_sim.py
```

## 服务端口

| 服务 | 端口 | 说明 |
|------|------|------|
| Arithmetic Server | 8000 | MCP 算术服务 |
| Website Builder Agent | 10000 | A2A 网站构建智能体 |
| Host Agent | 10001 | A2A 主控智能体 |
| Arithmetic Agent | 10002 | A2A 算术智能体 |
| Client | STDIN | 命令行客户端 |

## 使用示例

### 方式一：通过命令行客户端

```bash
docker exec -it mn.client python -m app.cmd.cmd --agent http://host:10001
```

输入查询，如：
```
请计算 15 + 27 的结果
```

## A2A 协议

智能体之间通过 A2A 协议进行通信。每个智能体暴露出 `/.well-known/agent.json` 端点供服务发现。

### Agent Card 示例

```json
{
  "name": "arithmetic_agent",
  "description": "提供基本算术运算服务",
  "url": "http://ari:10002",
  "version": "1.0.0"
}
```

## MCP 协议

MCP 服务器提供工具函数，供智能体调用。

### Arithmetic Server 工具

- `add(a, b)`: 加法运算
- `subtract(a, b)`: 减法运算
- `multiply(a, b)`: 乘法运算
- `divide(a, b)`: 除法运算

## 网络监控

系统会自动记录以下指标：

- **LLM 调用**：模型名称、延迟、Token 使用量
- **A2A 调用**：智能体间请求时延、成功率
- **MCP 调用**：工具调用时延、参数、返回值

日志输出格式兼容 JSON，便于后续分析。

## 依赖管理

项目使用 `uv` 进行依赖管理：

```bash
# 安装新依赖
uv add <package>

# 同步依赖
uv sync
```