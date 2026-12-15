# 003OB · Redis 预习 · 优质参考文章清单

> 配套 `003OBRedis预习填空题.md`（98 题 / 9 模块）。先读文章打底，再回去填空。
> 来源：知乎搜索 API（按赞同数排序）+ Redis 官方文档 + antirez 博客，均经梯子外网核实可访问。
> 📅 生成：2026-12-15

---

## 🌍 英文权威源（官方 / 作者原文）

| 主题 | 文章 | 链接 |
|---|---|---|
| 持久化（官方） | Redis Persistence · Redis Docs | https://redis.io/docs/latest/operate/oss_and_stack/management/persistence/ |
| 集群扩容（官方） | Scale with Redis Cluster · Redis Docs | https://redis.io/docs/latest/operate/oss_and_stack/management/scaling/ |
| HyperLogLog 原理（作者原文） | Redis new data structure: the HyperLogLog · antirez | https://antirez.com/news/75 |

> 官方文档是英文一手资料，面试讲原理时引用最稳；antirez 是 Redis 作者本人。

---

## 📚 中文优质文章（按模块，知乎赞同数排序）

### 模块一·基础与数据类型

- https://zhuanlan.zhihu.com/p/487583440
- https://www.zhihu.com/question/384184784/answer/1963651212349014298

### 模块二·性能与IO多路复用

- https://www.zhihu.com/question/563209865/answer/3203521855
- https://www.zhihu.com/question/55818031/answer/2026212738326705255
- https://www.zhihu.com/question/422815669/answer/1994499358901682573
- https://zhuanlan.zhihu.com/p/2067021845086392685

### 模块三·持久化

- https://zhuanlan.zhihu.com/p/646362807
- https://zhuanlan.zhihu.com/p/100885432
- https://www.zhihu.com/question/485504576/answer/2019731690675775314

### 模块四·高可用

- https://zhuanlan.zhihu.com/p/663851226
- https://zhuanlan.zhihu.com/p/680612053
- https://zhuanlan.zhihu.com/p/647505284
- https://zhuanlan.zhihu.com/p/1916135345008935034

### 模块五·缓存设计

- https://www.zhihu.com/question/484022509/answer/2064780277533126845
- https://zhuanlan.zhihu.com/p/1905705426063950725
- https://www.zhihu.com/question/36413559/answer/2103204458046011197

### 模块六·过期与内存淘汰

- https://www.zhihu.com/question/484205746/answer/1979167277061530270
- https://zhuanlan.zhihu.com/p/2108141370003154315

### 模块七·事务Lua与Pipeline

- https://zhuanlan.zhihu.com/p/1947087775947022935

### 模块八·分布式锁

- https://www.zhihu.com/question/300767410/answer/1996587996447801883
- https://zhuanlan.zhihu.com/p/629247043
- https://zhuanlan.zhihu.com/p/745274384
- https://zhuanlan.zhihu.com/p/414997890

### 模块九·底层数据结构

- https://zhuanlan.zhihu.com/p/1962833569622765953
- https://zhuanlan.zhihu.com/p/1926203108821799864
- https://www.zhihu.com/question/420580654/answer/2915055032

---

## 💡 使用建议

1. **先读英文官方文档**打底（持久化、集群两篇），再读对应模块的中文高赞文章。
2. 中文文章优先看 **JavaGuide / 小林coding / 千问云** 这类系统长文，比零散面经质量高。
3. 读完一个模块就回去做对应填空，对答案版核验，讲得出来才算过。
4. 分布式锁、底层数据结构（跳表/SDS）是面试重灾区，建议精读 + 动手验证。