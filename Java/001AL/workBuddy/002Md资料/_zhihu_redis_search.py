# -*- coding: utf-8 -*-
import json, time, urllib.parse, urllib.request

SECRET = "c9815cd67404c209c56b0d7f1c9656cac417bbbe"
PROXY = "http://127.0.0.1:10808"
API = "https://developer.zhihu.com/api/v1/content/zhihu_search"

proxy_handler = urllib.request.ProxyHandler({"http": PROXY, "https": PROXY})
opener = urllib.request.build_opener(proxy_handler)

def search(query, count=8, sort="VoteUpCount:desc"):
    params = urllib.parse.urlencode({"Query": query, "Count": count, "SortBy": sort})
    url = f"{API}?{params}"
    req = urllib.request.Request(url, headers={
        "Authorization": f"Bearer {SECRET}",
        "X-Request-Timestamp": str(int(time.time())),
        "Content-Type": "application/json",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
    })
    resp = opener.open(req, timeout=30)
    data = json.loads(resp.read())
    items = data.get("Data", {}).get("Items", []) or []
    out = []
    for it in items:
        out.append({
            "title": it.get("Title", ""),
            "url": it.get("Url", ""),
            "votes": it.get("VoteUpCount", 0),
            "comments": it.get("CommentCount", 0),
            "author": it.get("AuthorName", ""),
            "excerpt": (it.get("ContentText", "") or "")[:120],
        })
    return out

# 按文档 9 大模块组织查询词
QUERIES = {
    "模块一·基础与数据类型": [
        "Redis 数据类型 string hash list set zset 底层",
        "Redis 为什么做缓存 与 MySQL 区别",
        "Redis HyperLogLog 用途 原理",
    ],
    "模块二·性能与IO多路复用": [
        "Redis 为什么快 单线程 IO多路复用 epoll",
        "Redis 6.0 多线程 IO 读写",
        "select poll epoll 区别",
    ],
    "模块三·持久化": [
        "Redis 持久化 RDB AOF 区别 选型",
        "Redis AOF 重写 混合持久化",
        "Redis RDB fork 写时复制 COW",
    ],
    "模块四·高可用": [
        "Redis 主从复制 原理 psync",
        "Redis 哨兵 Sentinel 故障转移",
        "Redis Cluster 集群 16384 槽 MOVED ASK",
    ],
    "模块五·缓存设计": [
        "Redis 缓存穿透 击穿 雪崩 解决方案",
        "Redis 缓存一致性 双写 延迟双删",
        "Redis 布隆过滤器 原理 误判",
    ],
    "模块六·过期与内存淘汰": [
        "Redis 过期删除策略 惰性删除 定期删除",
        "Redis 内存淘汰策略 LRU LFU",
        "Redis 内存碎片 整理",
    ],
    "模块七·事务Lua与Pipeline": [
        "Redis 事务 MULTI EXEC WATCH 回滚",
        "Redis Lua 脚本 原子性",
        "Redis Pipeline 管道 原理",
    ],
    "模块八·分布式锁": [
        "Redis 分布式锁 SETNX Redisson 看门狗",
        "RedLock 红锁 原理 缺陷",
        "Redisson 可重入锁 原理",
    ],
    "模块九·底层数据结构": [
        "Redis SDS 简单动态字符串 原理",
        "Redis 跳表 skiplist 原理 排名",
        "Redis zset 底层 压缩列表 listpack quicklist",
    ],
}

results = {}
for module, qs in QUERIES.items():
    results[module] = []
    for q in qs:
        try:
            items = search(q, count=6)
            results[module].append({"query": q, "items": items})
            print(f"[OK] {module} | {q} -> {len(items)} 条")
        except Exception as e:
            results[module].append({"query": q, "error": str(e)})
            print(f"[ERR] {module} | {q} -> {e}")
        time.sleep(1.2)

with open("redis_zhihu_results.json", "w", encoding="utf-8") as f:
    json.dump(results, f, ensure_ascii=False, indent=2)
print("\nSAVED redis_zhihu_results.json")