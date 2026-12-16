JSBridge 的原理？	JS 通过注入对象/Scheme/prompt 调 Native；Native 通过 evaluateJS 调 window 上的 JS 回调
为什么要 callbackId？	异步回调需要标识把 Native 的响应对应到具体的 JS 调用
Promise 化怎么实现？	invoke 返回 Promise，callbackId 存 resolve/reject，回调时按 id 取回并 resolve
ready 队列解决什么？	JSBridge 注入时机的竞态，JS 早于 Native 就绪时缓存调用
JS 调 Native 哪种方式最好？	注入全局对象高效，Scheme 兼容性最好；通常注入为主 + Scheme 兜底
如何防止内存泄漏？	回调后删除 callbacks 项 + 超时清理
参数太大怎么办？	不走 Scheme，改由 Native 本地存储后传引用 id
如何保证安全？	Native 校验域名/方法白名单、参数校验，JS 侧不暴露敏感能力