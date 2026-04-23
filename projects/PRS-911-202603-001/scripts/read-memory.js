/**
 * 保时捷911项目 - Redis 母体记忆读取工具
 * 
 * 用途：从 Redis 母体读取项目记忆
 * 执行：node scripts/read-memory.js <key>
 * 示例：node scripts/read-memory.js prs911_overview
 */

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

redis.on('error', (err) => {
  console.error('❌ Redis 连接失败:', err.message);
  process.exit(1);
});

/**
 * 读取并格式化记忆内容
 */
async function readMemory(key) {
  const prefix = 'agent_wukong_';
  const memoryKey = `${prefix}${key}`;
  
  try {
    const data = await redis.get(memoryKey);
    
    if (!data) {
      console.log(`\n⚠️ 未找到记忆：${memoryKey}`);
      console.log('💡 可用键名:');
      console.log('   prs911_overview     - 项目概览');
      console.log('   prs911_team         - 团队信息');
      console.log('   prs911_tasks        - 任务清单');
      console.log('   prs911_risks        - 风险跟踪');
      console.log('   prs911_timeline     - 时间线');
      return;
    }

    const parsed = JSON.parse(data);
    
    console.log(`\n📖 [${key}] 记忆内容:\n`);
    console.log('='.repeat(60));
    console.log(JSON.stringify(parsed, null, 2));
    console.log('='.repeat(60));
    
    // 显示最后更新时间
    if (parsed.updatedAt) {
      const updateDate = new Date(parsed.updatedAt);
      console.log(`\n🕐 最后更新：${updateDate.toLocaleString('zh-CN')} by ${parsed.updatedBy || 'unknown'}`);
    }

  } catch (error) {
    console.error('❌ 读取失败:', error.message);
    throw error;
  } finally {
    await redis.quit();
  }
}

// 主程序
const key = process.argv[2];

if (!key) {
  console.log('\n❌ 请提供记忆键名\n');
  console.log('用法：node scripts/read-memory.js <key>\n');
  console.log('示例:');
  console.log('  node scripts/read-memory.js prs911_overview');
  console.log('  node scripts/read-memory.js prs911_tasks');
  console.log('  node scripts/read-memory.js prs911_risks\n');
  console.log('可用键名:');
  console.log('  prs911_overview     - 项目概览');
  console.log('  prs911_team         - 团队信息');
  console.log('  prs911_tasks        - 任务清单');
  console.log('  prs911_risks        - 风险跟踪');
  console.log('  prs911_timeline     - 时间线\n');
  process.exit(1);
}

readMemory(key).catch((err) => {
  console.error(err);
  process.exit(1);
});
