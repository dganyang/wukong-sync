const { Document, Packer, Paragraph, TextRun, AlignmentType, HeadingLevel } = require('docx');
const fs = require('fs');

const doc = new Document({
  styles: {
    default: { 
      document: { 
        run: { font: "Arial", size: 24 } 
      } 
    },
    paragraphStyles: [
      { 
        id: "Title", 
        name: "Title", 
        basedOn: "Normal",
        run: { size: 36, bold: true, color: "000000", font: "Arial" },
        paragraph: { spacing: { before: 240, after: 120 }, alignment: AlignmentType.CENTER } 
      },
      { 
        id: "Heading1", 
        name: "Heading 1", 
        basedOn: "Normal", 
        next: "Normal", 
        quickFormat: true,
        run: { size: 28, bold: true, color: "000000", font: "Arial" },
        paragraph: { spacing: { before: 180, after: 120 }, outlineLevel: 0 } 
      }
    ]
  },
  sections: [{
    properties: { 
      page: { 
        margin: { top: 1440, right: 1440, bottom: 1440, left: 1440 } 
      } 
    },
    children: [
      // 标题
      new Paragraph({ 
        heading: HeadingLevel.TITLE, 
        children: [new TextRun("林伟峰 - 本周工作计划")] 
      }),
      
      // 周期信息
      new Paragraph({ 
        alignment: AlignmentType.CENTER,
        spacing: { after: 200 },
        children: [new TextRun("📅 周期：2026-04-08 至 2026-04-14")] 
      }),
      
      new Paragraph({ 
        alignment: AlignmentType.CENTER,
        spacing: { after: 400 },
        children: [new TextRun("👤 负责人：林伟峰（项目/客户跟进/复购）")] 
      }),
      
      // 分隔线
      new Paragraph({ 
        alignment: AlignmentType.CENTER,
        children: [new TextRun("────────────────────────────────────────")] 
      }),
      
      // 任务列表标题
      new Paragraph({ 
        heading: HeadingLevel.HEADING_1,
        spacing: { before: 200, after: 100 },
        children: [new TextRun("📋 本周核心任务")] 
      }),
      
      // 任务1
      new Paragraph({ 
        spacing: { before: 100, after: 50 },
        children: [
          new TextRun({ text: "1. ", bold: true }),
          new TextRun("8号出3版菱形造型高度图纸进行打印确认外观修改")
        ] 
      }),
      
      // 任务2
      new Paragraph({ 
        spacing: { before: 50, after: 50 },
        children: [
          new TextRun({ text: "2. ", bold: true }),
          new TextRun("面具治具8号进行完工一款，剩下1款本周完工")
        ] 
      }),
      
      // 任务3
      new Paragraph({ 
        spacing: { before: 50, after: 50 },
        children: [
          new TextRun({ text: "3. ", bold: true }),
          new TextRun("宝马mini车灯贴片完工发货")
        ] 
      }),
      
      // 任务4
      new Paragraph({ 
        spacing: { before: 50, after: 50 },
        children: [
          new TextRun({ text: "4. ", bold: true }),
          new TextRun("911门板喇叭方案确认")
        ] 
      }),
      
      // 任务5
      new Paragraph({ 
        spacing: { before: 50, after: 50 },
        children: [
          new TextRun({ text: "5. ", bold: true }),
          new TextRun("911仪表本周外观完工")
        ] 
      }),
      
      // 任务6
      new Paragraph({ 
        spacing: { before: 50, after: 50 },
        children: [
          new TextRun({ text: "6. ", bold: true }),
          new TextRun("本周与客户进行验证4款车灯第一版数据")
        ] 
      }),
      
      // 任务7
      new Paragraph({ 
        spacing: { before: 50, after: 100 },
        children: [
          new TextRun({ text: "7. ", bold: true }),
          new TextRun("本周与客户进行确认cls老款门板饰板外观")
        ] 
      }),
      
      // 分隔线
      new Paragraph({ 
        alignment: AlignmentType.CENTER,
        spacing: { before: 200 },
        children: [new TextRun("────────────────────────────────────────")] 
      }),
      
      // 底部信息
      new Paragraph({ 
        alignment: AlignmentType.CENTER,
        spacing: { before: 100 },
        children: [new TextRun({ text: "生成时间：2026-04-08", italics: true })] 
      })
    ]
  }]
});

Packer.toBuffer(doc).then(buffer => {
  fs.writeFileSync("/Users/misszhang/.real/users/user-63be64ac827428b23a4391bd26807f93/workspace/2026-04-08_林伟峰本周计划.docx", buffer);
  console.log("文档已生成：2026-04-08_林伟峰本周计划.docx");
});
