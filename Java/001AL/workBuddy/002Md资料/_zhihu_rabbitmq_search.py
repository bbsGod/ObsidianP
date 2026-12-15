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

QUERIES = {
    "模块一·架构与核心概念": [
        "RabbitMQ 架构 Exchange Queue Binding 原理",
        "RabbitMQ 与 Kafka RocketMQ 区别 选型",
    ],
    "模块二·消息分发模式": [
        "RabbitMQ 工作模式 direct fanout topic 路由",
        "RabbitMQ 交换机类型 区别",
    ],
    "模块三·消息可靠性": [
        "RabbitMQ 消息不丢失 confirm ack 持久化",
        "RabbitMQ 生产者 confirm 机制 原理",
    ],
    "模块四·高可用": [
        "RabbitMQ 集群 镜像队列 高可用",
        "RabbitMQ 普通集群 镜像集群 区别",
    ],
    "模块五·延迟消息与死信队列": [
        "RabbitMQ 死信队列 TTL 延迟消息",
        "RabbitMQ 延迟队列 插件 队头阻塞",
    ],
    "模块六·幂等限流与事务": [
        "RabbitMQ 重复消费 幂等 防重",
        "RabbitMQ 限流 basicQos prefetch",
        "RabbitMQ 事务机制 txSelect",
    ],
}

results = {}
for module, qs in QUERIES.items():
    results[module] = []
    for q in qs:
        try:
            items = search(q, count=8)
            results[module].append({"query": q, "items": items})
            print(f"[OK] {module} | {q} -> {len(items)}")
        except Exception as e:
            results[module].append({"query": q, "error": str(e)})
            print(f"[ERR] {module} | {q} -> {e}")
        time.sleep(1.2)

with open("rabbitmq_zhihu_results.json", "w", encoding="utf-8") as f:
    json.dump(results, f, ensure_ascii=False, indent=2)
print("\nSAVED rabbitmq_zhihu_results.json")