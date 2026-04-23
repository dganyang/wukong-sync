#!/bin/bash
# 创建关联客户字段（双向关联到客户表）

dws aitable field create \
  --base-id N7dx2rn0Jb2NP0p3S6PEmMOoJMGjLRb3 \
  --table-id wsKdaJ0 \
  --name "关联客户" \
  --type bidirectionalLink \
  --config '{"foreignTableId":"8BwE5FZ","symmetricFieldName":"关联项目"}' \
  --format json
