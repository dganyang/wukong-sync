/**
 * 保时捷911项目 - 每日日报生成脚本
 * 
 * 用途：汇总当日任务完成情况，生成日报并同步到 Redis 母体
 * 执行：node scripts/daily-report.js [日期]
 * 示例：node scripts/daily-report.js 2026-04-01
 *       node scripts/daily-report.js （默认今天）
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
 * 生成日报内容
 */
async function generateDailyReport(dateStr) {
  const date = dateStr ? new Date(dateStr) : new Date();
  const today = date.toISOString().split('T')[0];
  
  console.log(`📝 生成 ${today} 的日报...\n`);

  // 读取当前任务和风险数据
  const tasksData = await redis.get('agent_wukong_prs911_tasks');
  const risksData = await redis.get('agent_wukong_prs911_risks');
  const overviewData = await redis.get('agent_wukong_prs911_overview');

  if (!tasksData || !overviewData) {
    console.error('❌ 未找到项目数据，请先运行 init-project-memory.js');
    return;
  }

  const tasks = JSON.parse(tasksData);
  const risks = risksData ? JSON.parse(risksData) : null;
  const overview = JSON.parse(overviewData);

  // 统计任务状态
  const completedToday = tasks.tasks.filter(t => t.completedAt && t.completedAt.startsWith(today));
  const inProgress = tasks.tasks.filter(t => t.status === '进行中');
  const pending = tasks.tasks.filter(t => t.status === '待办' || t.status === 'urgent');
  const overdue = tasks.tasks.filter(t => {
    if (t.status === '已完成') return false;
    return t.dueDate < today;
  });

  // 生成日报内容
  const dailyLog = {
    date: today,
    projectId: overview.projectId,
    projectName: overview.projectName,
    summary: {
      totalTasks: tasks.tasks.length,
      completedToday: completedToday.length,
      inProgress: inProgress.length,
      pending: pending.length,
      overdue: overdue.length,
      overallProgress: overview.progress
    },
    completed: completedToday.map(t => ({
      id: t.id,
      name: t.name,
      assignee: t.assignee
    })),
    inProgress: inProgress.map(t => ({
      id: t.id,
      name: t.name,
      assignee: t.assignee,
      dueDate: t.dueDate
    })),
    upcoming: pending
      .filter(t => t.dueDate >= today && t.dueDate <= addDays(today, 3))
      .map(t => ({
        id: t.id,
        name: t.name,
        assignee: t.assignee,
        dueDate: t.dueDate
      })),
    risks: risks ? risks.risks.filter(r => r.level === 'high') : [],
    notes: [],
    generatedAt: new Date().toISOString(),
    generatedBy: 'wukong'
  };

  // 写入 Redis
  const logKey = `agent_wukong_daily_log_${today.replace(/-/g, '')}`;
  await redis.set(logKey, JSON.stringify(dailyLog, null, 2));
  console.log(`✅ 日报已保存到：${logKey}`);

  // 同步到共享知识
  const sharedStatus = {
    agent: 'wukong',
    project: overview.projectId,
    date: today,
    type: 'daily_report',
    summary: dailyLog.summary,
    highlights: completedToday.length > 0 
      ? `完成${completedToday.length}项任务`
      : '无新完成任务',
    alerts: overdue.length > 0 
      ? `⚠️ 有${overdue.length}项任务延期`
      : null,
    timestamp: new Date().toISOString()
  };

  await redis.set('shared_daily_status', JSON.stringify(sharedStatus, null, 2));
  console.log('✅ 日报已同步到共享知识\n');

  // 输出日报摘要
  console.log('📊 日报摘要:');
  console.log('='.repeat(60));
  console.log(`📅 日期：${today}`);
  console.log(`🏎️ 项目：${overview.projectName}`);
  console.log(`📈 整体进度：${overview.progress}%`);
  console.log('');
  console.log(`✅ 今日完成：${completedToday.length}项`);
  completedToday.forEach(t => console.log(`   - ${t.name} (${t.assignee})`));
  console.log('');
  console.log(`🔄 进行中：${inProgress.length}项`);
  inProgress.forEach(t => console.log(`   - ${t.name} (截止：${t.dueDate})`));
  console.log('');
  console.log(`⏰ 未来 3 天到期：${dailyLog.upcoming.length}项`);
  dailyLog.upcoming.forEach(t => console.log(`   - ${t.name} (${t.assignee}, 截止：${t.dueDate})`));
  console.log('');
  
  if (overdue.length > 0) {
    console.log(`⚠️ 延期任务：${overdue.length}项`);
    overdue.forEach(t => console.log(`   - ${t.name} (应截止：${t.dueDate})`));
    console.log('');
  }

  if (risks && risks.risks.filter(r => r.level === 'high').length > 0) {
    console.log('🚨 高风险项:');
    risks.risks.filter(r => r.level === 'high').forEach(r => {
      console.log(`   - ${r.description} (负责人：${r.owner})`);
    });
    console.log('');
  }

  console.log('='.repeat(60));
  console.log('\n💡 你可以将上述内容复制到钉钉群或微信工作群\n');

  // 生成 Markdown 格式日报（便于复制）
  const markdown = generateMarkdown(dailyLog);
  console.log('📋 Markdown 格式:\n');
  console.log(markdown);

  return dailyLog;
}

/**
 * 辅助函数：日期加减
 */
function addDays(dateStr, days) {
  const date = new Date(dateStr);
  date.setDate(date.getDate() + days);
  return date.toISOString().split('T')[0];
}

/**
 * 生成 Markdown 格式日报
 */
function generateMarkdown(dailyLog) {
  let md = `## 🏎️ 保时捷911项目日报\n\n`;
  md += `**日期**: ${dailyLog.date}\n`;
  md += `**项目**: ${dailyLog.projectName}\n`;
  md += `**整体进度**: ${dailyLog.summary.overallProgress}%\n\n`;

  md += `### ✅ 今日完成（${dailyLog.summary.completedToday}项）\n`;
  if (dailyLog.completed.length > 0) {
    dailyLog.completed.forEach(t => {
      md += `- ${t.name}（${t.assignee}）\n`;
    });
  } else {
    md += `无\n`;
  }
  md += '\n';

  md += `### 🔄 进行中（${dailyLog.summary.inProgress}项）\n`;
  if (dailyLog.inProgress.length > 0) {
    dailyLog.inProgress.forEach(t => {
      md += `- ${t.name}（${t.assignee}，截止：${t.dueDate}）\n`;
    });
  } else {
    md += `无\n`;
  }
  md += '\n';

  md += `### ⏰ 未来 3 天到期（${dailyLog.upcoming.length}项）\n`;
  if (dailyLog.upcoming.length > 0) {
    dailyLog.upcoming.forEach(t => {
      md += `- ${t.name}（${t.assignee}，截止：${t.dueDate}）\n`;
    });
  } else {
    md += `无\n`;
  }
  md += '\n';

  if (dailyLog.summary.overdue > 0) {
    md += `### ⚠️ 延期任务（${dailyLog.summary.overdue}项）\n`;
    // 需要从原始数据获取延期任务
    md += '\n';
  }

  if (dailyLog.risks && dailyLog.risks.length > 0) {
    md += `### 🚨 高风险项\n`;
    dailyLog.risks.forEach(r => {
      md += `- ${r.description}（负责人：${r.owner}）\n`;
    });
    md += '\n';
  }

  md += `---\n`;
  md += `*由悟空自动生成*`;

  return md;
}

// 主程序
const dateArg = process.argv[2];
generateDailyReport(dateArg).catch((err) => {
  console.error(err);
  process.exit(1);
}).finally(async () => {
  await redis.quit();
});
