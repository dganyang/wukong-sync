/**
 * 保时捷911项目 - Redis 母体记忆初始化脚本
 * 
 * 用途：将项目基础信息写入 Redis 母体，供其他 AI Agent 读取
 * 执行：node scripts/init-project-memory.js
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

redis.on('connect', () => {
  console.log('✅ Redis 连接成功');
});

/**
 * 项目核心记忆数据结构
 */
const projectMemory = {
  // 1. 项目概览
  prs911_overview: {
    projectId: 'PRS-911-202603-001',
    projectName: '保时捷911 内饰升级项目（991.1/991.2 → 992）',
    client: '林伟峰（个人车主）',
    startDate: '2026-03-26',
    endDate: '2026-05-12',
    totalDays: 48,
    budget: 100000,
    currency: 'CNY',
    status: '进行中',
    phase: '阶段 1-需求分析',
    progress: 15,
    description: '将保时捷911 老款车型（991.1/991.2）内饰升级为最新款 992 风格，追求 90% 以上原厂匹配度',
    deliverables: ['门板', '中控台', '仪表台', '马鞍区域', '一键启动系统'],
    updatedAt: new Date().toISOString(),
    updatedBy: 'wukong'
  },

  // 2. 团队成员
  prs911_team: {
    members: [
      { 
        name: '许洋', 
        role: '项目负责人', 
        responsibilities: ['客户沟通', '资源协调', '项目把控', '质量验收'],
        contact: '微信/电话',
        status: 'active'
      },
      { 
        name: '林伟峰', 
        role: '项目经理/客户', 
        responsibilities: ['进度跟踪', '任务分配', '文档管理'],
        contact: '微信',
        status: 'active'
      },
      { 
        name: '郭鹏程', 
        role: '设计主管', 
        responsibilities: ['技术方案设计', '图纸审核'],
        contact: '微信',
        status: 'active'
      },
      { 
        name: '黄师傅', 
        role: '工程顾问', 
        responsibilities: ['方案评估', '图纸复核', '实装调试'],
        contact: '微信',
        status: 'active'
      },
      { 
        name: '待定', 
        role: '设计人员', 
        responsibilities: ['3D 建模', '扫描作业'],
        contact: '招聘中',
        status: 'urgent'
      }
    ],
    communication: {
      primary: '微信群：保时捷911 内饰升级项目群',
      meetings: '每周五下午 3 点线上会议',
      dailyStandup: '每日 10:00（可选）'
    },
    updatedAt: new Date().toISOString(),
    updatedBy: 'wukong'
  },

  // 3. 任务清单
  prs911_tasks: {
    tasks: [
      { 
        id: 'T001', 
        name: '完成技术评估报告', 
        status: '进行中', 
        priority: 'high', 
        assignee: '郭鹏程', 
        dueDate: '2026-03-28',
        description: '评估技术可行性，输出书面报告',
        completedAt: null
      },
      { 
        id: 'T002', 
        name: '确定设计人员', 
        status: 'urgent', 
        priority: 'high', 
        assignee: '林伟峰', 
        dueDate: '2026-03-28',
        description: '招聘或外包 3D 建模人员',
        completedAt: null
      },
      { 
        id: 'T003', 
        name: '客户资料收集', 
        status: '待办', 
        priority: 'medium', 
        assignee: '许洋', 
        dueDate: '2026-03-27',
        description: '收集老款车图片、视频等资料',
        completedAt: null
      },
      { 
        id: 'T004', 
        name: '技术方案评审会议', 
        status: '待办', 
        priority: 'high', 
        assignee: '全体', 
        dueDate: '2026-03-29',
        description: '周五下午 16:00 召开技术评审会',
        completedAt: null
      },
      { 
        id: 'T005', 
        name: '合同签订', 
        status: '待办', 
        priority: 'high', 
        assignee: '许洋', 
        dueDate: '2026-03-30',
        description: '与客户签订正式合同',
        completedAt: null
      },
      { 
        id: 'T006', 
        name: '新款车租车确认', 
        status: '待办', 
        priority: 'medium', 
        assignee: '许洋', 
        dueDate: '2026-04-01',
        description: '通过阿虎联系租车，用于扫描',
        completedAt: null
      },
      { 
        id: 'T007', 
        name: '老款车和配件接收', 
        status: '待办', 
        priority: 'medium', 
        assignee: '许洋', 
        dueDate: '2026-04-01',
        description: '接收客户车辆和配件',
        completedAt: null
      },
      { 
        id: 'T008', 
        name: '新款车扫描', 
        status: '待办', 
        priority: 'high', 
        assignee: '待定', 
        dueDate: '2026-04-05',
        description: '租用新款车进行 3D 扫描',
        completedAt: null
      },
      { 
        id: 'T009', 
        name: '老款车扫描完成', 
        status: '待办', 
        priority: 'high', 
        assignee: '待定', 
        dueDate: '2026-04-12',
        description: '完成老款车和配件的 3D 扫描',
        completedAt: null
      }
    ],
    summary: {
      total: 9,
      completed: 1,
      inProgress: 2,
      pending: 6,
      urgent: 1
    },
    updatedAt: new Date().toISOString(),
    updatedBy: 'wukong'
  },

  // 4. 风险跟踪
  prs911_risks: {
    risks: [
      { 
        id: 'R001', 
        description: '设计人员未到位', 
        level: 'high', 
        impact: '影响 3D 扫描和建模进度', 
        mitigation: '加速招聘，考虑外包', 
        owner: '林伟峰',
        status: 'open'
      },
      { 
        id: 'R002', 
        description: '新款车租车资源未确认', 
        level: 'medium', 
        impact: '影响扫描时间安排', 
        mitigation: '本周内确认租车', 
        owner: '许洋',
        status: 'open'
      },
      { 
        id: 'R003', 
        description: '老款车和配件接收时间未确认', 
        level: 'medium', 
        impact: '影响项目启动', 
        mitigation: '与客户确认时间', 
        owner: '许洋',
        status: 'open'
      },
      { 
        id: 'R004', 
        description: '客户期望管理', 
        level: 'medium', 
        impact: '可能导致需求变更', 
        mitigation: '定期沟通，书面确认', 
        owner: '许洋',
        status: 'open'
      }
    ],
    summary: {
      high: 1,
      medium: 3,
      low: 0
    },
    updatedAt: new Date().toISOString(),
    updatedBy: 'wukong'
  },

  // 5. 里程碑时间线
  prs911_timeline: {
    milestones: [
      { 
        id: 'M0', 
        name: '项目启动', 
        date: '2026-03-26', 
        status: 'completed',
        description: '召开项目启动会议'
      },
      { 
        id: 'M1', 
        name: '技术方案评审', 
        date: '2026-03-29', 
        status: 'upcoming',
        description: '评审技术可行性'
      },
      { 
        id: 'M2', 
        name: '合同签订', 
        date: '2026-03-30', 
        status: 'upcoming',
        description: '客户签订合同'
      },
      { 
        id: 'M3', 
        name: '新款车扫描', 
        date: '2026-04-05', 
        status: 'upcoming',
        description: '租车 1 天进行扫描'
      },
      { 
        id: 'M4', 
        name: '老款车扫描完成', 
        date: '2026-04-12', 
        status: 'upcoming',
        description: '完成所有扫描工作'
      },
      { 
        id: 'M5', 
        name: '实物调校完成', 
        date: '2026-04-22', 
        status: 'upcoming',
        description: '形成标准样车'
      },
      { 
        id: 'M6', 
        name: '3D 建模完成', 
        date: '2026-04-30', 
        status: 'upcoming',
        description: '完成工程模型'
      },
      { 
        id: 'M7', 
        name: '验证件打印完成', 
        date: '2026-05-05', 
        status: 'upcoming',
        description: '3D 打印验证件'
      },
      { 
        id: 'M8', 
        name: '实车验证完成', 
        date: '2026-05-08', 
        status: 'upcoming',
        description: '验收测试'
      },
      { 
        id: 'M9', 
        name: '客户方案汇报', 
        date: '2026-05-10', 
        status: 'upcoming',
        description: '客户最终确认'
      },
      { 
        id: 'M10', 
        name: '图纸交付', 
        date: '2026-05-12', 
        status: 'upcoming',
        description: '最终交付'
      }
    ],
    criticalPath: ['M1', 'M2', 'M3', 'M4', 'M6', 'M9', 'M10'],
    updatedAt: new Date().toISOString(),
    updatedBy: 'wukong'
  }
};

/**
 * 初始化项目记忆
 */
async function initProjectMemory() {
  console.log('🚀 开始初始化保时捷911项目记忆...\n');

  try {
    const prefix = 'agent_wukong_';
    
    for (const [key, value] of Object.entries(projectMemory)) {
      const memoryKey = `${prefix}${key}`;
      
      await redis.set(memoryKey, JSON.stringify(value, null, 2));
      console.log(`✅ 已写入：${memoryKey}`);
    }

    // 写入共享知识
    const sharedKnowledge = {
      project_update: {
        projectId: 'PRS-911-202603-001',
        type: 'project_initialized',
        message: '保时捷911项目记忆已初始化',
        timestamp: new Date().toISOString(),
        writer: 'wukong'
      }
    };

    await redis.set('shared_project_update', JSON.stringify(sharedKnowledge, null, 2));
    console.log('✅ 已写入：shared_project_update');

    console.log('\n✅ 项目记忆初始化完成！\n');
    console.log('📖 你可以使用以下命令验证：');
    console.log('   node scripts/read-memory.js prs911_overview');
    console.log('   node scripts/read-memory.js prs911_tasks');
    console.log('   node scripts/read-memory.js prs911_risks\n');

  } catch (error) {
    console.error('❌ 初始化失败:', error.message);
    throw error;
  } finally {
    await redis.quit();
  }
}

// 执行初始化
initProjectMemory().catch((err) => {
  console.error(err);
  process.exit(1);
});
