# 🤖 Redis 母体记忆 - 脚本使用说明

> **用途**: 管理保时捷911项目的 Redis 母体记忆  
> **适用**: 悟空（项目助理）、技术人员

---

## 一、环境准备

### 1.1 安装 Node.js

本项目使用 Node.js 运行脚本，确保已安装 Node.js 14+：

```bash
node --version
# 应显示 v14.x.x 或更高版本
```

如未安装，请从 [nodejs.org](https://nodejs.org) 下载安装。

### 1.2 安装依赖

在项目根目录执行：

```bash
cd /Users/misszhang/.real/users/user-63be64ac827428b23a4391bd26807f93/workspace/projects/PRS-911-202603-001
npm init -y
npm install ioredis
```

### 1.3 验证 Redis 连接

```bash
node scripts/read-memory.js prs911_overview
```

如显示连接错误，请检查：
- 网络连接是否正常
- `config/agents.json` 中的 Redis 凭据是否正确
- Redis 服务器是否可访问

---

## 二、核心脚本说明

### 2.1 init-project-memory.js - 初始化项目记忆

**用途**: 将项目基础信息写入 Redis 母体

**执行时机**: 
- 项目启动时（一次性）
- 需要重置项目数据时

**执行命令**:
```bash
node scripts/init-project-memory.js
```

**预期输出**:
```
✅ Redis 连接成功
🚀 开始初始化保时捷911项目记忆...

✅ 已写入：agent_wukong_prs911_overview
✅ 已写入：agent_wukong_prs911_team
✅ 已写入：agent_wukong_prs911_tasks
✅ 已写入：agent_wukong_prs911_risks
✅ 已写入：agent_wukong_prs911_timeline
✅ 已写入：shared_project_update

✅ 项目记忆初始化完成！

📖 你可以使用以下命令验证：
   node scripts/read-memory.js prs911_overview
   node scripts/read-memory.js prs911_tasks
   node scripts/read-memory.js prs911_risks
```

**写入的数据**:
- 项目概览（基本信息、预算、周期）
- 团队成员（角色、职责、联系方式）
- 任务清单（9 项初始任务）
- 风险跟踪（4 项已识别风险）
- 里程碑时间线（11 个关键节点）

---

### 2.2 read-memory.js - 读取项目记忆

**用途**: 从 Redis 母体读取并显示项目数据

**执行时机**: 
- 需要查看项目状态时
- 调试数据问题时
- 与其他 AI Agent 共享数据前验证

**执行命令**:
```bash
# 读取项目概览
node scripts/read-memory.js prs911_overview

# 读取团队信息
node scripts/read-memory.js prs911_team

# 读取任务清单
node scripts/read-memory.js prs911_tasks

# 读取风险跟踪
node scripts/read-memory.js prs911_risks

# 读取时间线
node scripts/read-memory.js prs911_timeline
```

**预期输出** (以 prs911_overview 为例):
```
📖 [prs911_overview] 记忆内容:

============================================================
{
  "projectId": "PRS-911-202603-001",
  "projectName": "保时捷911 内饰升级项目（991.1/991.2 → 992）",
  "client": "林伟峰（个人车主）",
  "startDate": "2026-03-26",
  "endDate": "2026-05-12",
  "totalDays": 48,
  "budget": 100000,
  "status": "进行中",
  "phase": "阶段 1-需求分析",
  "progress": 15,
  ...
}
============================================================

🕐 最后更新：2026/4/1 下午 4:30:00 by wukong
```

**不带参数的帮助信息**:
```bash
node scripts/read-memory.js
```

将显示所有可用的键名和使用示例。

---

### 2.3 daily-report.js - 生成每日日报

**用途**: 汇总当日任务完成情况，生成日报并同步到 Redis

**执行时机**: 
- 每日 18:00-18:30
- 需要补生成历史日报时

**执行命令**:
```bash
# 生成今日日报（默认）
node scripts/daily-report.js

# 生成指定日期的日报
node scripts/daily-report.js 2026-04-01
```

**预期输出**:
```
📝 生成 2026-04-01 的日报...

✅ 日报已保存到：agent_wukong_daily_log_20260401
✅ 日报已同步到共享知识

📊 日报摘要:
============================================================
📅 日期：2026-04-01
🏎️ 项目：保时捷911 内饰升级项目（991.1/991.2 → 992）
📈 整体进度：15%

✅ 今日完成：0 项

🔄 进行中：2 项
   - 完成技术评估报告（郭鹏程，截止：2026-03-28）
   - 确定设计人员（林伟峰，截止：2026-03-28）

⏰ 未来 3 天到期：3 项
   - 客户资料收集（许洋，截止：2026-03-27）
   - 技术方案评审会议（全体，截止：2026-03-29）
   - 合同签订（许洋，截止：2026-03-30）

🚨 高风险项:
   - 设计人员未到位（负责人：林伟峰）

============================================================

💡 你可以将上述内容复制到钉钉群或微信工作群

📋 Markdown 格式:

## 🏎️ 保时捷911项目日报

**日期**: 2026-04-01
**项目**: 保时捷911 内饰升级项目（991.1/991.2 → 992）
**整体进度**: 15%
...
```

**生成的数据**:
- 保存到 `agent_wukong_daily_log_YYYYMMDD`
- 同步到 `shared_daily_status`（供其他 AI 读取）
- 输出 Markdown 格式便于复制发送

---

## 三、扩展开发指南

### 3.1 添加新的记忆键

在 `init-project-memory.js` 的 `projectMemory` 对象中添加：

```javascript
const projectMemory = {
  // ... 现有键 ...
  
  // 新增：客户信息
  prs911_client: {
    name: '林伟峰',
    company: '个人车主',
    contact: '微信/电话',
    preferences: '追求高品质，注重细节',
    updatedAt: new Date().toISOString(),
    updatedBy: 'wukong'
  }
};
```

### 3.2 创建自定义脚本

参考 `daily-report.js` 的结构：

```javascript
const Redis = require('ioredis');
const path = require('path');
const fs = require('fs');

// 读取配置
const configPath = path.join(__dirname, '../config/agents.json');
const config = JSON.parse(fs.readFileSync(configPath, 'utf8'));

// 创建 Redis 连接
const redis = new Redis({
  host: config.redis.host,
  port: config.redis.port,
  username: config.redis.username,
  password: config.redis.password,
  db: config.redis.db
});

async function customFunction() {
  // 你的逻辑
  const data = await redis.get('agent_wukong_prs911_tasks');
  console.log(data);
}

customFunction()
  .catch(console.error)
  .finally(() => redis.quit());
```

### 3.3 与其他 AI Agent 协作

#### 读取诸葛孔明的市场策略

```javascript
const marketStrategy = await redis.get('agent_zhuge_market_strategy');
console.log('诸葛的市场策略:', JSON.parse(marketStrategy));
```

#### 写入共享知识

```javascript
await redis.set('shared_project_update', JSON.stringify({
  type: 'milestone_completed',
  milestone: '技术评审',
  timestamp: new Date().toISOString(),
  writer: 'wukong'
}, null, 2));
```

---

## 四、故障排查

### 问题 1: Redis 连接失败

**错误信息**:
```
❌ Redis 连接失败：Connection timeout
```

**解决方案**:
1. 检查网络连接：`ping r-bp1u4epuxmni1ydb8upd.redis.rds.aliyuncs.com`
2. 验证配置文件 `config/agents.json` 中的凭据
3. 确认 Redis 服务器状态正常
4. 检查防火墙设置

### 问题 2: 模块未找到 (ioredis)

**错误信息**:
```
Error: Cannot find module 'ioredis'
```

**解决方案**:
```bash
npm install ioredis
```

### 问题 3: 记忆键不存在

**错误信息**:
```
⚠️ 未找到记忆：agent_wukong_prs911_overview
```

**解决方案**:
1. 先运行初始化脚本：`node scripts/init-project-memory.js`
2. 检查键名拼写是否正确（区分大小写）

### 问题 4: JSON 解析失败

**错误信息**:
```
SyntaxError: Unexpected token in JSON
```

**解决方案**:
1. 使用 `read-memory.js` 查看原始数据
2. 检查是否有手动修改过 Redis 数据
3. 重新运行初始化脚本

---

## 五、最佳实践

### 5.1 数据更新规范

✅ **推荐做法**:
```javascript
// 1. 读取现有数据
const data = await redis.get('agent_wukong_prs911_tasks');
const tasks = JSON.parse(data);

// 2. 修改数据
tasks.tasks[0].status = '已完成';
tasks.tasks[0].completedAt = new Date().toISOString();
tasks.updatedAt = new Date().toISOString();
tasks.updatedBy = 'wukong';

// 3. 写回 Redis
await redis.set('agent_wukong_prs911_tasks', JSON.stringify(tasks, null, 2));
```

❌ **不推荐**:
- 直接覆盖整个对象（会丢失元数据）
- 不更新 `updatedAt` 和 `updatedBy` 字段
- 不同步到共享知识

### 5.2 命名规范

| 类型 | 命名格式 | 示例 |
|------|---------|------|
| 项目记忆 | `prs911_<类别>` | `prs911_overview` |
| 每日日志 | `daily_log_YYYYMMDD` | `daily_log_20260401` |
| 共享知识 | `shared_<主题>` | `shared_project_update` |
| 其他 Agent | `agent_<名称>_<键名>` | `agent_zhuge_market_strategy` |

### 5.3 安全注意事项

⚠️ **重要**:
- 不要将 `config/agents.json` 提交到公开代码库
- Redis 密码不要硬编码在脚本中
- 定期备份重要数据（虽然 Redis 有持久化）
- 敏感信息（如客户电话）加密存储

---

## 六、性能优化

### 6.1 批量操作

❌ **低效做法**（多次连接）:
```javascript
for (const key of keys) {
  const redis = new Redis(config);
  await redis.set(key, value);
  await redis.quit();
}
```

✅ **高效做法**（复用连接）:
```javascript
const redis = new Redis(config);
for (const key of keys) {
  await redis.set(key, value);
}
await redis.quit();
```

### 6.2 数据压缩

对于大数据量，可以使用压缩：

```javascript
const zlib = require('zlib');
const util = require('util');
const gzip = util.promisify(zlib.gzip);
const gunzip = util.promisify(zlib.gunzip);

// 写入时压缩
const compressed = await gzip(JSON.stringify(largeData));
await redis.set('large_data', compressed);

// 读取时解压
const compressed = await redis.get('large_data');
const data = JSON.parse((await gunzip(compressed)).toString());
```

---

## 七、监控与告警

### 7.1 健康检查脚本

创建 `scripts/health-check.js`:

```javascript
const Redis = require('ioredis');
// ... 配置省略 ...

async function healthCheck() {
  const redis = new Redis(config);
  
  try {
    // 检查连接
    await redis.ping();
    console.log('✅ Redis 连接正常');
    
    // 检查关键数据
    const keys = [
      'agent_wukong_prs911_overview',
      'agent_wukong_prs911_tasks',
      'agent_wukong_prs911_risks'
    ];
    
    for (const key of keys) {
      const exists = await redis.exists(key);
      if (exists) {
        console.log(`✅ ${key} 存在`);
      } else {
        console.log(`❌ ${key} 不存在`);
      }
    }
    
    // 检查数据新鲜度
    const overview = JSON.parse(await redis.get('agent_wukong_prs911_overview'));
    const lastUpdate = new Date(overview.updatedAt);
    const hoursSinceUpdate = (Date.now() - lastUpdate) / 1000 / 3600;
    
    if (hoursSinceUpdate > 24) {
      console.log(`⚠️ 数据已超过${Math.round(hoursSinceUpdate)}小时未更新`);
    } else {
      console.log(`✅ 数据新鲜（${Math.round(hoursSinceUpdate)}小时前更新）`);
    }
    
  } finally {
    await redis.quit();
  }
}

healthCheck();
```

### 7.2 定时执行

使用 cron 定时检查：

```bash
# 每天上午 9 点执行健康检查
0 9 * * * node /path/to/scripts/health-check.js
```

---

## 八、附录

### A. 完整键名列表

| 键名 | 说明 | 数据类型 | 更新频率 |
|------|------|---------|---------|
| `agent_wukong_prs911_overview` | 项目概览 | JSON | 每周 |
| `agent_wukong_prs911_team` | 团队信息 | JSON | 按需 |
| `agent_wukong_prs911_tasks` | 任务清单 | JSON | 每日 |
| `agent_wukong_prs911_risks` | 风险跟踪 | JSON | 每周 |
| `agent_wukong_prs911_timeline` | 时间线 | JSON | 按需 |
| `agent_wukong_daily_log_YYYYMMDD` | 每日日志 | JSON | 每日 |
| `shared_daily_status` | 共享日报 | JSON | 每日 |
| `shared_project_update` | 项目更新 | JSON | 按需 |

### B. 相关文档

- [项目管理方法总览](../00-项目启动/项目管理方法总览.md)
- [项目管理方案](../项目管理方案.md)
- [钉钉AI表格快速配置指南](../钉钉AI表格快速配置指南.md)

### C. 技术支持

遇到问题时：
1. 查看本文档的「故障排查」章节
2. 检查 Redis 连接和配置
3. 联系诸葛孔明（技术顾问）

---

**文档维护**: 悟空（项目助理）  
**最后更新**: 2026-04-01  
**版本号**: v1.0
