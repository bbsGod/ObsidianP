# 004OB · RabbitMQ 预习 · 优质参考文章清单

> 配套 `004OBRabbitMQ预习填空题.md`（40 题 / 6 模块）。先读文章打底，再回去填空。
> 来源：知乎搜索 API（按赞同数排序）+ RabbitMQ 官方文档，均经梯子外网核实可访问。
> 📅 生成：2026-12-15

---

## 🌍 英文权威源（RabbitMQ 官方文档）

| 主题 | 文章 | 链接 |
|---|---|---|
| 入门教程总览（六种模式全覆盖） | RabbitMQ Tutorials · 官方 | https://www.rabbitmq.com/tutorials |
| 消息不丢（Confirm + Ack） | Consumer Acknowledgements and Publisher Confirms · 官方 | https://www.rabbitmq.com/docs/confirms |
| 死信队列（模块五核心） | Dead Letter Exchanges · 官方 | https://www.rabbitmq.com/docs/dlx |
| 高可用新范式（Quorum Queue，替代经典镜像队列） | Quorum Queues · 官方 | https://www.rabbitmq.com/docs/quorum-queues |

> 官方文档是英文一手资料。注意：经典镜像队列（Mirrored Queues）已被官方标记弃用，新集群推荐 **Quorum Queue**（基于 Raft），面试讲高可用时提这个是加分项。

---

## 📚 中文优质文章（按模块，知乎赞同数排序）

### 模块一 · 架构与核心概念

- **[576赞] 新来个技术总监，把 RabbitMQ 讲的那叫一个透彻** —— 楼仔
  - https://zhuanlan.zhihu.com/p/554203671
- **[118赞] 理解 RabbitMQ Exchange** —— 张琼芳
  - https://zhuanlan.zhihu.com/p/37198933
- **[105赞] 图解RabbitMQ** —— Doing
  - https://zhuanlan.zhihu.com/p/48779080
- **[6赞] 消息队列原理和选型：Kafka、RocketMQ、RabbitMQ 和 ActiveMQ** —— CRUD
  - https://zhuanlan.zhihu.com/p/2084320588311614057

### 模块二 · 消息分发模式

- **[21赞] 深入剖析RabbitMQ：原理、场景与实战攻略** —— Loong
  - https://zhuanlan.zhihu.com/p/18247786668
- **[1赞] RabbitMQ 五种工作模型详解：从一条消息的去向，到实际业务中的选型** —— 懒惰的毛先生
  - https://zhuanlan.zhihu.com/p/2109240384870269932

### 模块三 · 消息可靠性（如何不丢）

- **[86赞] 横贯八方揭秘 RabbitMQ、RocketMQ、Kafka 的核心原理** —— 敲代码的程序汪
  - https://zhuanlan.zhihu.com/p/553837179
- **[70赞] 90%的Java程序员都扛不住这波消息中间件的面试四连炮** —— 慕课网
  - https://zhuanlan.zhihu.com/p/72728396
- **[40赞] 『假如我是面试官』RabbitMQ我会这样问** —— Java旅途
  - https://zhuanlan.zhihu.com/p/382584036
- **[134赞] mq消息积压中，突然mq挂了/数据库挂了怎么处理**（实战视角，涉及可靠性兜底） —— 互联网科技小于哥
  - https://www.zhihu.com/question/475985829/answer/2193034297

### 模块四 · 高可用

- **[30赞] 深入解读 RabbitMQ 高可用架构与设计原理** —— 玩AI的老运维
  - https://zhuanlan.zhihu.com/p/1926312156497938311
- **[9赞] 面试必看：RabbitMQ 高频考点** —— KimFu
  - https://zhuanlan.zhihu.com/p/700254526
- 配合上方官方 **Quorum Queues** 一文读（新集群范式）。

### 模块五 · 延迟消息与死信队列

- **[51赞] 面试官：如何在 Kafka 中实现延迟消息**（思路对比，RabbitMQ 死信方案可对照） —— IT杨秀才
  - https://zhuanlan.zhihu.com/p/1987891075516490860
- **[2赞] RabbitMQ 延迟队列的三种实现方案** —— 代码包子
  - https://zhuanlan.zhihu.com/p/2085368505474589174
- **[1赞] 订单超时自动关闭，RabbitMQ死信队列与延迟队列实战** —— 会编程的吕洞宾
  - https://zhuanlan.zhihu.com/p/2077531965939512367
- 配合上方官方 **Dead Letter Exchanges** 一文读。

### 模块六 · 幂等、限流与事务

- **[237赞] 面试官：消息队列这些我必问** —— 动力节点
  - https://zhuanlan.zhihu.com/p/140885460
- **[55赞] 什么是幂等？如何解决幂等性问题** —— SamDeepThinking
  - https://www.zhihu.com/question/534651475/answer/2023012771990704617
- **[2赞] 百度面试官：RabbitMQ 如何防止重复消费？5种解决方案** —— 犬小哈
  - https://zhuanlan.zhihu.com/p/2042009555714979581

---

## 💡 使用建议

1. **先读官方 Tutorials**（六种模式全覆盖，对应模块一、二），再读楼仔 576 赞长文补中文视角。
2. 模块三「消息不丢」是面试最高频：confirm/ack/持久化三件套，官方 confirms 文档 + 慕课网面试文对照读。
3. 模块五死信队列：官方 DLX 文档最权威；中文实战文选带订单超时案例的。
4. 高可用注意新旧范式差异：经典镜像队列已弃用，**Quorum Queue（Raft）** 是现行方案，面试说出来加分。
5. 读完一个模块就回去做对应填空，对答案版核验，讲得出来才算过。