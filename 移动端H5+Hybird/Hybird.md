# 一、移动web开发的特点
优点：
1.入门简单，成本低（H5+框架）
2.
# 二、混合App开发的特点
1.优点
1.开发效率高，android和ios都可以用
2.更新和部署比较方便
# 三、混合开发的原则
1.交互性强的原生做（如H5做的比较受限的页面）
如：
高契合度表示：页面主要以静态的方式展示，轻量级的用户交互，对实时，性能要求不高
低契合度表示：需要复杂的页面渲染，高频次的用户交互，对实时，性能的要求有较高要求
```js
<table>
  <tr>
    <td></td>
    <td>页面展示</td>
    <td>用户交互</td>
    <td>原生依赖</td>
    <td>性能负荷</td>
    <td>契合度</td>
  </tr>
  <tr>
    <td>电商</td>
    <td>静态</td>
    <td>低</td>
    <td>低</td>
    <td>低</td>
    <td>高</td>
  </tr>
  <tr>
    <td>电资讯商</td>
    <td>静态</td>
    <td>低</td>
    <td>低</td>
    <td>低</td>
    <td>高</td>
  </tr>
  <tr>
    <td>图书</td>
    <td>静态</td>
    <td>低</td>
    <td>低</td>
    <td>低</td>
    <td>高</td>
  </tr>
  <tr>
    <td>o2o</td>
    <td>静态</td>
    <td>中</td>
    <td>低</td>
    <td>低</td>
    <td>高</td>
  </tr>
  <tr>
    <td>社交</td>
    <td>静态+动态</td>
    <td>中</td>
    <td>低</td>
    <td>低</td>
    <td>高</td>
  </tr>
  <tr>
    <td>影音</td>
    <td>静态+动态</td>
    <td>低</td>
    <td>中</td>
    <td>中</td>
    <td>中</td>
  </tr>
  <tr>
    <td>地图</td>
    <td>静态+动态</td>
    <td>中</td>
    <td>高</td>
    <td>低</td>
    <td>中</td>
  </tr>
  <tr>
    <td>loT</td>
    <td>静态</td>
    <td>中</td>
    <td>高</td>
    <td>低</td>
    <td>中</td>
  </tr>
  <tr>
    <td>直播</td>
    <td>动态</td>
    <td>中</td>
    <td>高</td>
    <td>中</td>
    <td>中</td>
  </tr>
  <tr>
    <td>休闲手游</td>
    <td>动态</td>
    <td>中</td>
    <td>中</td>
    <td>中</td>
    <td>中</td>
  </tr>
  <tr>
    <td>动作手游</td>
    <td>动态</td>
    <td>高</td>
    <td>高</td>
    <td>高</td>
    <td>低</td>
  </tr>
</table>
```
2.都能做的H5做
3.做不了的原生做
4.业务关联性强的H5做，如多场景使用的页面
# 四、APP与H5交互方式：
scheme(android的页面跳转协议），常用来处理
1.APP端的不同页面跳转
2.根据uri跳转到另外的APP指定页面
3.接收服务器端下发的uri跳转APP对应页面
4.常见的url的Scheme的格式为[scheme协议名称]://[host]/[path]?[query]
5.Scheme 传参过长（尤其 iOS）会截断 → 大参数改为 Native 先写本地、JS 传 id
桥接层JsBridge
# 五、Hybrid中native能力设计和调试
### 5.1 账号体系建设
登录打通方式：
1.（推荐）直连方式使用ajax请求接口，token由客户段存入cookie中，如果没有登陆则在底层唤起登陆框，
2.前端获取到token后放入header里调用接口。
### 5.2 头部设计
1.标题，背景图片
2.分享（图片，图文，小程序）
3.返回，关闭
4.导航
### 5.3 功能交互设计
1.相册，扫码，GPS
2.唤醒app或下载app
3.唤醒原生页面
4.打开新webview中的h5
5.分享（图片，图文，小程序）
### 5.4 协议调试和文档维护
1.app端提供测试后门
2.前端准备测试demo
3.及时更新文档和demo
### 5.5 多场景判断和统一收口
1.跳转地址方法
2.设备环境判断
3.app判断
4.内嵌环境判断
# 六、JSBridge封装
### 6.1 jsbridge核心封装
  ```js
    // jsbridge.js
    class JSBridge {
      constructor() {
        this.callbacks = {};        // callbackId -> { resolve, reject }
        this.handlers = {};         // Native 主动调 JS 的 handler
        this.queue = [];            // ready 前的调用缓存
        this.callbackId = 0;
        this.ready = false;
        this.isIOS = /iPhone|iPad|iPod/i.test(navigator.userAgent);

        this._listenReady();
        this._registerNativeCallback();
      }

      // 1. 监听桥注入完成,JS 执行早于 Native 注入桥对象 → 用 ready 队列缓存调用，注入完成后 flush
      _listenReady() {
        // Native 注入完成后触发该事件（或与 Native 约定轮询全局对象）
        document.addEventListener('JSBridgeReady', () => this._flushQueue());

        // 兜底：若 Native 已提前注入好
        if (window.NativeBridge || window.webkit?.messageHandlers?.nativeBridge) {
          this._flushQueue();
        }
      }

      _flushQueue() {
        if (this.ready) return;
        this.ready = true;
        this.queue.forEach(msg => this._send(msg));
        this.queue = [];
      }

      // 2. 注册给 Native 调 JS 的全局回调
      _registerNativeCallback() {
        window.__jsbridge_callback__ = (msg) => this._handleMessage(msg);
      }

      // 3. 统一调用入口（Promise 化）
      invoke(method, params = {}, { timeout = 10000 } = {}) {
        return new Promise((resolve, reject) => {
          const id = `cb_${++this.callbackId}`;
          this.callbacks[id] = { resolve, reject };

          const msg = { method, params, callbackId: id };
          this._send(msg);

          // 超时保护，防止 Native 永不回调
          setTimeout(() => {
            if (this.callbacks[id]) {
              delete this.callbacks[id];
              reject(new Error(`JSBridge timeout: ${method}`));
            }
          }, timeout);
        });
      }

      // 4. 底层发送（屏蔽平台差异）
      _send(msg) {
        if (!this.ready) {
          this.queue.push(msg);   // 桥未就绪，先缓存
          return;
        }
        if (this.isIOS) {
          // iOS WKWebView
          window.webkit.messageHandlers.nativeBridge.postMessage(msg);
        } else if (window.NativeBridge?.call) {
          // Android 注入对象
          window.NativeBridge.call(JSON.stringify(msg));
        } else {
          // 兜底：URL Scheme,Scheme 传参过长（尤其 iOS）会截断 → 大参数改为 Native 先写本地、JS 传 id
          const iframe = document.createElement('iframe');
          iframe.style.display = 'none';
          iframe.src = `jsbridge://${msg.method}?callbackId=${msg.callbackId}&params=${encodeURIComponent(JSON.stringify(msg.params))}`;
          document.documentElement.appendChild(iframe);
          setTimeout(() => iframe.remove(), 0);
        }
      }

      // 5. 接收 Native 消息（回调 或 Native 主动调用）
      _handleMessage(msg) {
        // 场景 A：Native 回应 JS 的 invoke
        if (msg.responseId && this.callbacks[msg.responseId]) {
          const { resolve, reject } = this.callbacks[msg.responseId];
          delete this.callbacks[msg.responseId];
          msg.error ? reject(new Error(msg.error)) : resolve(msg.data);
          return;
        }
        // 场景 B：Native 主动调 JS 的 handler
        if (msg.handlerName && this.handlers[msg.handlerName]) {
          this.handlers[msg.handlerName](msg.data);
        }
      }

      // 6. 注册 JS 侧 handler，供 Native 调用
      registerHandler(name, handler) {
        this.handlers[name] = handler;
      }
    }

    export default new JSBridge();

  ```
### 6.2 API 层封装
```js
  // bridge-api.js
  import bridge from './jsbridge';

  export const getUserInfo = () => bridge.invoke('getUserInfo');
  export const closePage = () => bridge.invoke('closePage');
  export const openCamera = (options) => bridge.invoke('openCamera', options);

  // Native 主动推送事件，JS 注册处理
  export const onNetworkChange = (cb) => bridge.registerHandler('networkChange', cb);

```
### 6.3 业务层使用
```js
  import { getUserInfo, onNetworkChange } from '@/bridge/bridge-api';

  const user = await getUserInfo();     // Promise 化，像调普通接口一样
  onNetworkChange(({ type }) => console.log('网络变化:', type));

```