# Spring Boot 知识体系：一篇文章学会所有 Spring Boot 知识点

> 来源：[双越 AI club（微信公众号）](https://mp.weixin.qq.com/s/2d8rr9WE2YUNnSrbj-Livg)
> 作者：双越　发布时间：2026-12-08
> 版本说明：本文基于 **JDK 17 + Spring Boot 3.x + Maven + MySQL 8 + MyBatis**

本文写给 Spring Boot 初学者。读完你将掌握：创建项目、依赖管理、IoC/DI、配置文件、Web 接口开发、MyBatis 操作数据库、增删改查、事务、AOP、登录校验（JWT）、日志与测试，以及最终的打包部署。

全文用同一个「员工管理系统」小项目贯穿，你可以跟着一步步敲代码，最后得到一个能跑在服务器上的后端项目。

## 目录

1. [Spring Boot 是什么](#一spring-boot-是什么)
2. [快速上手：初始化第一个项目](#二快速上手初始化第一个项目)
3. [Maven 包管理](#三maven-包管理)
4. [Spring 核心思想：IoC 与 DI](#四spring-核心思想ioc-与-di)
5. [配置文件](#五配置文件)
6. [Web 开发与分层架构](#六web-开发与分层架构)
7. [连接数据库与 MyBatis](#七连接数据库与-mybatis)
8. [增删改查（CRUD）实战](#八增删改查crud-实战)
9. [AOP 面向切面编程](#九aop-面向切面编程)
10. [登录校验与权限控制](#十登录校验与权限控制)
11. [日志与测试](#十一日志与测试)
12. [常用进阶功能](#十二常用进阶功能)
13. [打包与部署](#十三打包与部署)
14. [总结与学习路线](#十四总结与学习路线)

---

## 一、Spring Boot 是什么

### 1.1 Spring、Spring MVC 与 Spring Boot 的关系

先用一个比喻理解三者：

- **Spring**：一个超大的"工具箱"，核心是帮你管理对象（IoC）和给方法增加通用功能（AOP），还提供数据库、事务、安全等一大堆模块。
- **Spring MVC**：Spring 工具箱里专门做 **Web 开发**的模块，负责接收浏览器 / 前端的请求并返回结果。
- **Spring Boot**：在 Spring 基础上做的"**一键装修**"。以前用 Spring 开发，要写大量 XML 配置、手动整合各种框架、自己配置 Tomcat，非常繁琐。Spring Boot 把这些全部自动化了。

一句话总结：**Spring Boot 不是新框架，而是让 Spring 更好用的"脚手架 + 自动配置"。**

### 1.2 Spring Boot 的核心特点

| 特点 | 说明 |
| --- | --- |
| 起步依赖（Starter） | 想做 Web 开发？引入一个 `spring-boot-starter-web` 就够了，相关的所有依赖自动带上 |
| 自动配置 | 检测到你引入了什么依赖，就自动帮你配置好对应功能，几乎不用写配置 |
| 内嵌服务器 | 内置 Tomcat，项目直接运行，不用再单独安装、部署 Tomcat |
| 约定大于配置 | 目录结构、默认端口、默认配置都有约定，不改也能跑 |
| 无需 XML | 基本全部用注解和 properties / yml 配置 |
| 生产级特性 | 自带健康检查、监控等功能 |

### 1.3 学习前的准备

1. **JDK 17**：Spring Boot 3.x 要求最低 JDK 17。命令行执行 `java -version` 检查。
2. **IDE**：推荐 IntelliJ IDEA（社区版也能用，但创建 Spring 项目向导是旗舰版功能，社区版可以用 start.spring.io 网站生成）。
3. **MySQL 8**：后面章节会用到。
4. **接口测试工具**：Postman 或 Apifox，用来发送 POST / PUT / DELETE 请求（浏览器地址栏只能发 GET）。

---

## 二、快速上手：初始化第一个项目

### 2.1 创建项目的三种方式

**方式一：Spring Initializr 网站（最通用）**

打开 <https://start.spring.io>，按下面填写：

- Project：**Maven**
- Language：**Java**
- Spring Boot：选择最新的 **3.x 稳定版**（不带 SNAPSHOT / M1 字样）
- Group：`com.example`
- Artifact：`emp-manage`
- Packaging：**Jar**
- Java：**17**
- Dependencies：先添加 **Spring Web**

点击 Generate 下载压缩包，解压后用 IDEA 打开即可。

**方式二：IDEA 创建**

`File → New → Project → Spring Boot`（旗舰版），其实就是内置了方式一的界面，填写项目是一样的。

**方式三：手动创建 Maven 项目**

自己写 `pom.xml` 引入依赖。不推荐初学者使用，了解即可。

> **小提示**：选择依赖时，选错了不要紧，后续随时可以在 `pom.xml` 里添加。

### 2.2 项目目录结构详解

生成的项目结构如下：

```text
emp-manage
├── pom.xml                                   # Maven 配置文件（依赖都在这）
└── src
    ├── main
    │   ├── java
    │   │   └── com.example.empmanage
    │   │       └── EmpManageApplication.java   # 启动类
    │   └── resources
    │       ├── application.properties   # 核心配置文件
    │       ├── static/                  # 静态资源（html、js、css、图片）
    │       └── templates/               # 模板页面（前后端不分离时才用）
    └── test
        └── java                         # 单元测试代码
```

各部分职责：

- `src/main/java`：**存放 Java 代码**。
- `src/main/resources`：**存放资源文件**，最重要的是 `application.properties`。
- `src/test`：存放测试代码。
- `pom.xml`：项目的"身份证 + 依赖清单"。

### 2.3 启动类与 @SpringBootApplication

```java
@SpringBootApplication
public class EmpManageApplication {

    public static void main(String[] args) {
        SpringApplication.run(EmpManageApplication.class, args);
    }
}
```

运行 `main` 方法，Spring Boot 就启动了。`@SpringBootApplication` 是一个**组合注解**，包含三个重要的注解：

1. `@SpringBootConfiguration`：标记这是一个配置类。
2. `@EnableAutoConfiguration`：**开启自动配置**，这是 Spring Boot "开箱即用"的关键。
3. `@ComponentScan`：**包扫描**，默认扫描启动类所在包及其子包下的所有组件。

> **新手最常见的坑**：把 Controller 等类放在启动类所在包的外面，结果接口访问 404。**所有代码都必须放在启动类所在包或其子包下。**

### 2.4 编写并运行第一个接口（Hello World）

在 `com.example.empmanage` 下新建 `controller` 包，创建 `HelloController`：

```java
package com.example.empmanage.controller;

import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
public class HelloController {

    @GetMapping("/hello")
    public String hello() {
        return "Hello, Spring Boot!";
    }
}
```

运行启动类，看到控制台输出类似下面的日志就表示成功：

```text
Tomcat started on port 8080 (http) with context path ''
Started EmpManageApplication in 1.8 seconds
```

浏览器访问 <http://localhost:8080/hello>，页面显示 `Hello, Spring Boot!`。

两个新注解的含义：

- `@RestController`：告诉 Spring 这个类是处理请求的，且返回值直接作为响应内容。
- `@GetMapping("/hello")`：当浏览器用 GET 方式访问 `/hello` 时，执行下面的方法。

恭喜，你已经写出了第一个后端接口！

---

## 三、Maven 包管理

### 3.1 Maven 是什么

Java 项目通常要用很多第三方 jar 包（比如操作数据库的、处理 JSON 的）。如果手动下载每个 jar 再放进项目，会很混乱，还要处理版本冲突。

**Maven** 是 Java 的**项目管理 / 构建工具**，主要做两件事：

1. **依赖管理**：你只需在 `pom.xml` 里写"我要用哪个库的哪个版本"，Maven 自动下载，并自动下载这个库依赖的其他库。
2. **项目构建**：编译、测试、打包，一条命令搞定。

**坐标**：Maven 用三个值唯一定位一个 jar 包，类似"地址"：

| 名称 | 含义 | 示例 |
| --- | --- | --- |
| groupId | 组织 / 公司名 | `org.springframework.boot` |
| artifactId | 项目名 | `spring-boot-starter-web` |
| version | 版本号 | `3.2.0` |

**仓库**：jar 包存放的地方。查找顺序是：**本地仓库**（你电脑上）→ **远程仓库**（Maven 中央仓库）。国内访问中央仓库较慢，建议在 Maven 的 `settings.xml` 配置阿里云镜像。

### 3.2 pom.xml 详解

```xml
<?xml version="1.0" encoding="UTF-8"?>
<project xmlns="http://maven.apache.org/POM/4.0.0" ...>
    <modelVersion>4.0.0</modelVersion>

    <!-- ① 父工程：统一管理 Spring Boot 全家桶的版本 -->
    <parent>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-parent</artifactId>
        <version>3.2.0</version>
    </parent>

    <!-- ② 本项目的坐标 -->
    <groupId>com.example</groupId>
    <artifactId>emp-manage</artifactId>
    <version>0.0.1-SNAPSHOT</version>

    <!-- ③ 全局属性 -->
    <properties>
        <java.version>17</java.version>
    </properties>

    <!-- ④ 依赖列表 -->
    <dependencies>
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-web</artifactId>
        </dependency>
    </dependencies>

    <!-- ⑤ 构建插件：用于打包 -->
    <build>
        <plugins>
            <plugin>
                <groupId>org.springframework.boot</groupId>
                <artifactId>spring-boot-maven-plugin</artifactId>
            </plugin>
        </plugins>
    </build>
</project>
```

逐块解读：

1. **parent**：继承 Spring Boot 的父工程。好处是**版本仲裁**：父工程已经规定好几百个常用依赖的兼容版本，所以上面引入 `starter-web` 时**不用写 version**。
2. **坐标**：你自己项目的"身份证"。
3. **properties**：定义变量，如 JDK 版本。
4. **dependencies**：依赖清单，需要什么加什么。
5. **build / plugin**：`spring-boot-maven-plugin` 负责把项目打成可以直接运行的 jar 包（第十三章会用到）。

### 3.3 起步依赖（Starter）

Starter 就是**一组依赖的打包**。常用的有：

| Starter | 作用 |
| --- | --- |
| `spring-boot-starter-web` | Web 开发（包含 Spring MVC、内嵌 Tomcat、JSON 处理） |
| `spring-boot-starter-test` | 测试（JUnit、Mockito 等） |
| `spring-boot-starter-validation` | 参数校验 |
| `spring-boot-starter-aop` | AOP 面向切面编程 |
| `spring-boot-starter-data-redis` | Redis |
| `spring-boot-starter-actuator` | 健康监控 |

**依赖传递**：你引入 `starter-web`，Maven 会自动把它依赖的 Tomcat、Spring MVC、Jackson 等一并引入，所以你在 IDEA 的 External Libraries 里会看到很多你没有写过的 jar 包。

> 添加完依赖后，IDEA 右下角或 Maven 面板会提示 **Reload / 刷新**，点一下让 Maven 下载新依赖。

### 3.4 常用 Maven 命令

| 命令 | 作用 |
| --- | --- |
| `mvn clean` | 清理 `target` 目录（删除之前编译 / 打包的产物） |
| `mvn compile` | 编译源代码 |
| `mvn test` | 运行测试 |
| `mvn package` | 打包（生成 jar） |
| `mvn install` | 打包并安装到本地仓库 |
| `mvn dependency:tree` | 查看依赖树，排查依赖冲突 |

常见组合：`mvn clean package`，先清理再打包。

---

## 四、Spring 核心思想：IoC 与 DI

这一章是整个 Spring 的**灵魂**，请耐心读完。

### 4.1 什么是 IoC（控制反转）

先看一段没有 IoC 的代码：

```java
public class EmpController {
    // 自己创建需要用到的对象
    private EmpService empService = new EmpServiceImpl();
}
```

问题：`EmpController` 自己 `new` 了 `EmpServiceImpl`，两个类就**紧紧绑定**在一起。如果以后想换成 `EmpServiceImpl2`，必须修改 `EmpController` 的代码，这就是**高耦合**。

**IoC（Inversion of Control，控制反转）**的思路是：**对象不再由自己创建，而是交给 Spring 容器统一创建和管理**，需要时由容器"送"过来。

- 传统方式：我需要什么，自己 `new`。
- IoC 方式：我需要什么，向容器"要"。

把"创建对象的控制权"从程序员手里**反转**给了 Spring 容器。

几个术语：

- **IoC 容器**：Spring 里负责创建、管理对象的"大池子"。
- **Bean**：被 IoC 容器管理的对象，就叫 Bean。

### 4.2 把对象交给容器管理：声明 Bean

在类上加注解，Spring 启动时就会扫描并把它创建为 Bean：

| 注解 | 用在哪 | 说明 |
| --- | --- | --- |
| `@Component` | 任意类 | 通用注解，不属于以下三层时用 |
| `@Controller` / `@RestController` | 控制层 | 接收请求 |
| `@Service` | 业务层 | 处理业务逻辑 |
| `@Repository` | 数据访问层 | 操作数据库（用 MyBatis 时一般用 `@Mapper`） |

后三个本质上都是 `@Component`，只是名字更能表达含义。

**第三方类怎么办？** 如果某个类不是你写的（没法加注解），用 `@Configuration` + `@Bean` 声明：

```java
@Configuration
public class CommonConfig {

    @Bean // 方法的返回值会被注册为 Bean
    public Random random() {
        return new Random();
    }
}
```

### 4.3 DI（依赖注入）

对象交给容器后，需要使用时怎么拿？这就是 **DI（Dependency Injection，依赖注入）**：容器把需要的对象"注入"到你的类里。

```java
@Service
public class EmpServiceImpl implements EmpService {
    ...
}

@RestController
public class EmpController {

    @Autowired // 从容器中找到 EmpService 类型的 Bean，自动赋值
    private EmpService empService;
}
```

可以这样理解：**IoC 是"把对象放进容器"，DI 是"从容器里取出来用"**，它们是同一件事的两面。

**三种注入方式：**

```java
// ① 字段注入：最简单，但不利于测试，Spring 官方不太推荐
@Autowired
private EmpService empService;

// ② Setter 注入
private EmpService empService;

@Autowired
public void setEmpService(EmpService empService) {
    this.empService = empService;
}

// ③ 构造器注入：官方推荐
private final EmpService empService;

public EmpController(EmpService empService) { // 只有一个构造器时 @Autowired 可省略
    this.empService = empService;
}
```

> 配合后文介绍的 Lombok，可以只写 `@RequiredArgsConstructor` 加上 `private final` 字段，自动生成构造器，非常简洁。

**注入冲突怎么办？** 如果同一接口有两个实现类，`@Autowired` 不知道选哪个，会报错。解决办法：

- `@Primary`：在其中一个实现类上加，设为默认首选。
- `@Qualifier("beanName")`：配合 `@Autowired`，按名称指定。
- `@Resource(name = "beanName")`：JDK 提供的注解，默认按名称注入。

`@Autowired` 与 `@Resource` 区别：`@Autowired` 是 Spring 提供的，默认**按类型**注入；`@Resource` 是 JDK 提供的，默认**按名称**注入。

### 4.4 Bean 的作用域与生命周期

**作用域**：默认情况下，容器里一个 Bean **只有一个实例**（`singleton` 单例），多次注入拿到的是同一个对象。如果需要每次都创建新的，用 `@Scope("prototype")`。

```java
@Scope("prototype")
@Component
public class MyBean {
}
```

| 作用域 | 说明 |
| --- | --- |
| singleton（默认） | 整个容器只有一个实例，启动时创建 |
| prototype | 每次获取都创建新实例 |

**生命周期回调**：

```java
@Component
public class MyBean {

    @PostConstruct // Bean 创建完成、依赖注入完毕后执行（做初始化）
    public void init() {
        System.out.println("初始化");
    }

    @PreDestroy // Bean 销毁前执行（做资源释放）
    public void destroy() {
        System.out.println("销毁");
    }
}
```

**循环依赖**：A 依赖 B，B 又依赖 A，称为循环依赖。Spring Boot 2.6 之后默认**禁止**循环依赖，会直接报错。遇到时应该重新设计类的职责，把共同依赖的部分拆出去，而不是强行开启。

---

## 五、配置文件

### 5.1 配置文件格式

Spring Boot 支持两种格式，放在 `src/main/resources` 下：

**application.properties**（键值对风格）：

```properties
server.port=8081
spring.datasource.url=jdbc:mysql://localhost:3306/emp_db
spring.datasource.username=root
```

**application.yml**（层级缩进风格，更简洁）：

```yaml
server:
  port: 8081
spring:
  datasource:
    url: jdbc:mysql://localhost:3306/emp_db
    username: root
```

yml 书写规则：

- 大小写敏感。
- 用**缩进表示层级**，必须用空格（不能用 Tab），同层级缩进必须一致。
- **冒号后面必须有一个空格**（`port: 8081`，写成 `port:8081` 会出错）。

两种格式功能一样，本文后面统一使用 `application.yml`，你喜欢哪种用哪种。如果两者同时存在，`properties` 优先级更高。

### 5.2 读取配置

自己的配置项也可以写在配置文件里，然后在代码中读取。

**方式一：@Value（读取单个值）**

```yaml
app:
  name: 员工管理系统
```

```java
@Component
public class AppInfo {

    @Value("${app.name}")
    private String name;
}
```

**方式二：@ConfigurationProperties（批量绑定到对象）**

```yaml
aliyun:
  oss:
    endpoint: https://oss-cn-hangzhou.aliyuncs.com
    bucket: my-bucket
```

```java
@Data
@Component
@ConfigurationProperties(prefix = "aliyun.oss") // 前缀对应配置里的路径
public class OssProperties {

    private String endpoint; // 自动绑定 aliyun.oss.endpoint
    private String bucket;   // 自动绑定 aliyun.oss.bucket
}
```

配置项很多时用第二种更优雅，也更容易维护。

### 5.3 常用内置配置项

```yaml
server:
  port: 8080                       # 端口号
  servlet:
    context-path: /api             # 统一访问前缀，访问地址变成 /api/xxx

spring:
  servlet:
    multipart:
      max-file-size: 10MB          # 单个文件上传大小限制
      max-request-size: 50MB       # 单次请求总大小限制
  jackson:
    date-format: yyyy-MM-dd HH:mm:ss  # JSON 返回时日期格式
    time-zone: GMT+8                  # 时区

logging:
  level:
    root: info                     # 全局日志级别
    com.example.empmanage: debug    # 指定包的日志级别
```

> 配置项很多，记不住很正常。在 IDEA 里编辑配置文件时，输入前缀会有**自动提示**，也可以查阅官方文档的 Application Properties 附录。

---

## 六、Web 开发与分层架构

### 6.1 三层架构

真实项目中，如果把"接收请求、处理业务、操作数据库"全写在一个类里，代码会变得难以维护。所以我们**按职责分层**：

```text
浏览器 / 前端
    │  HTTP 请求
    ▼
┌─────────────┐
│ Controller  │  控制层：接收请求、校验参数、返回响应
└──────┬──────┘
       ▼
┌─────────────┐
│  Service    │  业务层：处理业务逻辑、事务控制
└──────┬──────┘
       ▼
┌─────────────┐
│ Mapper(Dao) │  数据访问层：只负责与数据库交互（增删改查）
└──────┬──────┘
       ▼
    数据库
```

| 层 | 常见包名 | 注解 | 职责 |
| --- | --- | --- | --- |
| Controller | `controller` | `@RestController` | 接收请求、返回结果 |
| Service | `service`（接口）、`service.impl`（实现） | `@Service` | 业务逻辑 |
| Mapper | `mapper` | `@Mapper` | 操作数据库 |

其他常见包：

- `pojo`（或 `entity`）：实体类，对应数据库表。
- `utils`：工具类。
- `config`：配置类。
- `exception`：异常相关。

**调用流程**：`Controller → Service → Mapper`，**上层调用下层**，不能跨层、更不能反向调用。这样每层只关心自己的事，改一层不影响别的层。

### 6.2 路由与请求映射

"路由"就是**请求路径 → 处理方法**的对应关系。Spring MVC 用注解来定义：

```java
@RestController
@RequestMapping("/emps") // 类上：这个类下所有接口的公共前缀
public class EmpController {

    @GetMapping                    // GET    /emps        → 查询
    public Result list() { ... }

    @PostMapping                   // POST   /emps        → 新增
    public Result add() { ... }

    @PutMapping                    // PUT    /emps        → 修改
    public Result update() { ... }

    @DeleteMapping("/{id}")        // DELETE /emps/5      → 删除
    public Result delete() { ... }
}
```

| 注解 | 请求方式 | 一般用途 |
| --- | --- | --- |
| `@GetMapping` | GET | 查询 |
| `@PostMapping` | POST | 新增 |
| `@PutMapping` | PUT | 修改 |
| `@DeleteMapping` | DELETE | 删除 |
| `@RequestMapping` | 任意（可指定） | 通用，常用于类上定义前缀 |

**RESTful 风格**是一种接口设计规范：**用 URL 表示资源（名词），用请求方式表示动作**。

| 不推荐 | 推荐（RESTful） |
| --- | --- |
| `GET /getEmpById?id=1` | `GET /emps/1` |
| `POST /deleteEmp?id=1` | `DELETE /emps/1` |
| `POST /updateEmp` | `PUT /emps` |

### 6.3 接收请求参数

前端传参的方式不同，后端接收的注解也不同：

**① 查询字符串：`@RequestParam`（`?name=张三&age=20`）**

```java
@GetMapping("/search")
public Result search(@RequestParam String name, Integer age) {
    // 请求：GET /emps/search?name=张三&age=20
}
```

- 参数名与前端一致时，`@RequestParam` 可以省略。
- 默认**必须传**，如果可选，写成 `@RequestParam(required = false)`，或者设置默认值 `defaultValue = "1"`。
- 接收多个值（数组、集合）：`?ids=1&ids=2&ids=3` 或 `?ids=1,2,3`，用 `List<Integer> ids` 接收，并加上 `@RequestParam`。

**② 路径变量：`@PathVariable`（`/emps/5`）**

```java
@GetMapping("/{id}")
public Result getById(@PathVariable Integer id) { ... }
```

**③ JSON 请求体：`@RequestBody`（POST / PUT 常用）**

前端发送：

```json
{"name": "张三", "age": 25, "gender": 1}
```

后端用实体类接收：

```java
@PostMapping
public Result add(@RequestBody Emp emp) {
    // JSON 字段名需和 Emp 属性名一致，Spring 自动转换
}
```

**④ 日期参数**

```java
@GetMapping("/search")
public Result search(@DateTimeFormat(pattern = "yyyy-MM-dd") LocalDate begin) { ... }
```

**⑤ 简单实体参数**：多个查询参数名与实体类属性一致时，可直接用实体类接收（不加注解）。

> 记忆口诀：`?` 后面的用 `@RequestParam`，路径里的用 `@PathVariable`，JSON 用 `@RequestBody`。

### 6.4 统一响应结果

如果每个接口返回的数据格式都不一样，前端处理起来会很痛苦。所以项目通常约定一种**统一的返回格式**：

```json
{
  "code": 1,
  "msg": "success",
  "data": {"id": 1, "name": "张三"}
}
```

- `code`：状态码（如 1 成功，0 失败）。
- `msg`：提示信息。
- `data`：真正的业务数据。

封装一个 `Result` 类：

```java
@Data
@NoArgsConstructor
@AllArgsConstructor
public class Result<T> {

    private Integer code;
    private String msg;
    private T data;

    public static <T> Result<T> success(T data) {
        return new Result<>(1, "success", data);
    }

    public static <T> Result<T> success() {
        return new Result<>(1, "success", null);
    }

    public static <T> Result<T> error(String msg) {
        return new Result<>(0, msg, null);
    }
}
```

使用：

```java
@GetMapping("/{id}")
public Result<Emp> getById(@PathVariable Integer id) {
    Emp emp = empService.getById(id);
    return Result.success(emp);
}
```

Spring 会通过 **Jackson** 自动把 `Result` 对象转成 JSON 响应给前端（`@RestController` = `@Controller` + `@ResponseBody`）。

### 6.5 参数校验

不能相信前端传来的数据，后端必须校验。Spring Boot 提供了 Validation 工具。先引入依赖：

```xml
<dependency>
    <groupId>org.springframework.boot</groupId>
    <artifactId>spring-boot-starter-validation</artifactId>
</dependency>
```

在实体类属性上加校验注解：

```java
@Data
public class Emp {

    @NotBlank(message = "姓名不能为空")
    @Size(min = 2, max = 10, message = "姓名长度必须在2-10之间")
    private String name;

    @NotNull(message = "年龄不能为空")
    @Min(value = 18, message = "年龄不能小于18")
    private Integer age;

    @Email(message = "邮箱格式不正确")
    private String email;
}
```

在 Controller 参数前加 `@Valid`（或 `@Validated`）触发校验：

```java
@PostMapping
public Result add(@Valid @RequestBody Emp emp) { ... }
```

常用注解：

| 注解 | 作用 |
| --- | --- |
| `@NotNull` | 不能为 null |
| `@NotBlank` | 字符串不能为空（去除空格后） |
| `@NotEmpty` | 集合 / 字符串不能为空 |
| `@Size` | 长度 / 大小范围 |
| `@Min` / `@Max` | 最小 / 最大值 |
| `@Pattern` | 正则表达式 |
| `@Email` | 邮箱格式 |

校验失败会抛出异常，我们交给下一节的**全局异常处理**统一返回。

### 6.6 全局异常处理

程序运行中难免出现异常，如果不处理，前端会收到一堆难看的报错。如果每个方法都写 `try-catch`，代码又非常冗余。

Spring 提供了**全局异常处理器**，集中处理所有 Controller 抛出的异常：

```java
@RestControllerAdvice // 标记为全局异常处理类
public class GlobalExceptionHandler {

    // 处理参数校验失败
    @ExceptionHandler(MethodArgumentNotValidException.class)
    public Result handleValid(MethodArgumentNotValidException e) {
        String msg = e.getBindingResult().getFieldError().getDefaultMessage();
        return Result.error(msg);
    }

    // 处理自定义业务异常
    @ExceptionHandler(BusinessException.class)
    public Result handleBusiness(BusinessException e) {
        return Result.error(e.getMessage());
    }

    // 兜底：处理所有其他异常
    @ExceptionHandler(Exception.class)
    public Result handleException(Exception e) {
        e.printStackTrace(); // 实际项目用日志记录
        return Result.error("系统繁忙，请稍后重试");
    }
}
```

自定义业务异常：

```java
public class BusinessException extends RuntimeException {

    public BusinessException(String message) {
        super(message);
    }
}
```

在业务代码里直接抛出即可：

```java
if (emp == null) {
    throw new BusinessException("员工不存在");
}
```

这样不管哪一层抛异常，都会被统一处理成标准格式返回给前端。

### 6.7 跨域问题 CORS

**问题场景**：前端运行在 `http://localhost:5173`，后端在 `http://localhost:8080`，前端调接口时浏览器控制台报错：`has been blocked by CORS policy`。

**原因**：浏览器的**同源策略**——协议、域名、端口，**三者任一不同就是"跨域"**，浏览器默认阻止。

**解决方案一：@CrossOrigin**（加在 Controller 类或方法上，适合简单场景）

```java
@CrossOrigin
@RestController
public class EmpController { ... }
```

**解决方案二：全局 CORS 配置（推荐）**

```java
@Configuration
public class CorsConfig implements WebMvcConfigurer {

    @Override
    public void addCorsMappings(CorsRegistry registry) {
        registry.addMapping("/**")
                .allowedOriginPatterns("http://localhost:5173") // 允许的前端地址
                .allowedMethods("GET", "POST", "PUT", "DELETE", "OPTIONS")
                .allowedHeaders("*")
                .allowCredentials(true)
                .maxAge(3600);
    }
}
```

> 生产环境中常见的做法是**用 Nginx 做反向代理**，让前后端同域，从根本上避免跨域（见第十三章）。

---

## 七、连接数据库与 MyBatis

### 7.1 数据库准备

用 MySQL 创建库和两张表（部门表 `dept`、员工表 `emp`）：

```sql
CREATE DATABASE emp_db DEFAULT CHARACTER SET utf8mb4;
USE emp_db;

CREATE TABLE dept (
    id          INT PRIMARY KEY AUTO_INCREMENT COMMENT '主键',
    name        VARCHAR(20) NOT NULL UNIQUE COMMENT '部门名称',
    create_time DATETIME COMMENT '创建时间'
) COMMENT '部门表';

CREATE TABLE emp (
    id          INT PRIMARY KEY AUTO_INCREMENT COMMENT '主键',
    username    VARCHAR(20) NOT NULL UNIQUE COMMENT '用户名',
    password    VARCHAR(100) DEFAULT '123456' COMMENT '密码',
    name        VARCHAR(10) NOT NULL COMMENT '姓名',
    gender      TINYINT UNSIGNED NOT NULL COMMENT '性别：1男 2女',
    image       VARCHAR(300) COMMENT '头像地址',
    job         TINYINT UNSIGNED COMMENT '职位',
    entry_date  DATE COMMENT '入职日期',
    dept_id     INT COMMENT '所属部门id',
    create_time DATETIME COMMENT '创建时间',
    update_time DATETIME COMMENT '修改时间'
) COMMENT '员工表';

INSERT INTO dept(name, create_time) VALUES ('研发部', NOW()), ('市场部', NOW());
```

### 7.2 JDBC 与 ORM 思想

**JDBC** 是 Java 操作数据库的官方底层 API，用起来很繁琐：

```java
Connection conn = DriverManager.getConnection(url, user, pwd);
PreparedStatement ps = conn.prepareStatement("select * from emp where id = ?");
ps.setInt(1, 1);
ResultSet rs = ps.executeQuery();
while (rs.next()) {
    Emp emp = new Emp();
    emp.setId(rs.getInt("id"));
    emp.setName(rs.getString("name"));
    // ……每个字段都要手动赋值，还要手动关闭连接
}
```

痛点：代码冗长、手动封装结果集、重复劳动。

**ORM（Object-Relational Mapping，对象关系映射）**就是用来解决这个问题的：**把数据库的表和 Java 的类对应起来，一行数据对应一个对象，一个字段对应一个属性。** 框架帮你完成"SQL 结果 → 对象"的转换。

| 数据库 | Java |
| --- | --- |
| 表 `emp` | 类 `Emp` |
| 一行记录 | 一个 `Emp` 对象 |
| 列 `name` | 属性 `name` |

主流的 ORM 框架：

- **MyBatis**：你**自己写 SQL**，框架帮你做参数设置和结果映射。灵活，国内企业使用最广。
- **JPA / Hibernate**：基本不用写 SQL，通过对象操作自动生成 SQL。上手快，但复杂查询不如 MyBatis 灵活。

本文使用 MyBatis。

### 7.3 整合 MyBatis

**第一步：添加依赖**

```xml
<!-- MyBatis 整合包 -->
<dependency>
    <groupId>org.mybatis.spring.boot</groupId>
    <artifactId>mybatis-spring-boot-starter</artifactId>
    <version>3.0.3</version>
</dependency>
<!-- MySQL 驱动 -->
<dependency>
    <groupId>com.mysql</groupId>
    <artifactId>mysql-connector-j</artifactId>
    <scope>runtime</scope>
</dependency>
<!-- Lombok：简化实体类代码 -->
<dependency>
    <groupId>org.projectlombok</groupId>
    <artifactId>lombok</artifactId>
    <optional>true</optional>
</dependency>
```

**第二步：配置数据源**（`application.yml`）

```yaml
spring:
  datasource:
    driver-class-name: com.mysql.cj.jdbc.Driver
    url: jdbc:mysql://localhost:3306/emp_db?useSSL=false&serverTimezone=Asia/Shanghai&characterEncoding=utf8
    username: root
    password: 你的密码

mybatis:
  configuration:
    map-underscore-to-camel-case: true   # 开启驼峰命名映射
    log-impl: org.apache.ibatis.logging.stdout.StdOutImpl  # 控制台打印SQL（开发阶段使用）
```

Spring Boot 默认使用 **HikariCP** 作为**数据库连接池**。连接池的作用：提前创建好一批数据库连接放在池里，用的时候借、用完还，避免每次都重新建立连接，大幅提升性能。

**第三步：编写实体类**

```java
@Data               // Lombok：自动生成 getter / setter / toString 等
@NoArgsConstructor
@AllArgsConstructor
public class Emp {

    private Integer id;
    private String username;
    private String password;
    private String name;
    private Integer gender;
    private String image;
    private Integer job;
    private LocalDate entryDate;     // 对应列 entry_date（驼峰映射）
    private Integer deptId;
    private LocalDateTime createTime;
    private LocalDateTime updateTime;
}
```

**Lombok** 是一个通过注解自动生成样板代码的工具，常用注解：

| 注解 | 作用 |
| --- | --- |
| `@Getter` / `@Setter` | 生成 getter / setter |
| `@ToString` | 生成 toString |
| `@Data` | 以上全部 + equals / hashCode |
| `@NoArgsConstructor` | 无参构造 |
| `@AllArgsConstructor` | 全参构造 |
| `@Slf4j` | 自动生成日志对象 `log` |

> 使用 Lombok 需要在 IDEA 中安装 Lombok 插件（较新的 IDEA 已内置）。

**第四步：编写 Mapper 接口**

```java
@Mapper // 告诉 MyBatis：这是一个 Mapper，自动创建实现类并交给 IoC 容器
public interface EmpMapper {

    @Select("select * from emp where id = #{id}")
    Emp getById(Integer id);
}
```

你只写**接口 + SQL**，MyBatis 会通过**动态代理**自动生成实现类。这是 MyBatis 的魔法所在。

### 7.4 编写 SQL 的两种方式

**方式一：注解**（适合简单 SQL）

```java
@Select("select * from emp where id = #{id}")
Emp getById(Integer id);

@Delete("delete from emp where id = #{id}")
void deleteById(Integer id);
```

对应注解：`@Select`、`@Insert`、`@Update`、`@Delete`。

**方式二：XML 映射文件**（适合复杂 SQL，如动态 SQL）

规则：

1. XML 文件放在 `resources/com/example/empmanage/mapper/`，**路径与 Mapper 接口的包路径一致**，文件名与接口同名（`EmpMapper.xml`）。
2. `namespace` 属性 = Mapper 接口的**全类名**。
3. SQL 标签的 `id` = 接口中的**方法名**。

```xml
<?xml version="1.0" encoding="UTF-8" ?>
<!DOCTYPE mapper PUBLIC "-//mybatis.org//DTD Mapper 3.0//EN"
        "http://mybatis.org/dtd/mybatis-3-mapper.dtd">

<mapper namespace="com.example.empmanage.mapper.EmpMapper">

    <!-- resultType：每条结果封装成什么类型的对象 -->
    <select id="getById" resultType="com.example.empmanage.pojo.Emp">
        select * from emp where id = #{id}
    </select>

</mapper>
```

> 经验：**简单 SQL 用注解，复杂 SQL 用 XML**。

### 7.5 参数传递与动态 SQL

**`#{}` 与 `${}` 的区别（面试高频，务必掌握）**

| 对比 | `#{}` | `${}` |
| --- | --- | --- |
| 原理 | 预编译，参数用 `?` 占位 | 直接字符串拼接 |
| 安全性 | **安全**，可防止 SQL 注入 | **不安全**，有 SQL 注入风险 |
| 使用场景 | 绝大多数情况（传参） | 动态表名、列名、排序字段等 |

**永远优先用 `#{}`。**

SQL 注入示例：如果用拼接，用户输入 `' or '1'='1`，SQL 就会变成 `where name = '' or '1'='1'`，查出所有数据，造成严重安全问题。

**多个参数：** 接口方法有多个参数时，用 `@Param` 指定名称：

```java
@Select("select * from emp where name = #{name} and gender = #{gender}")
List<Emp> search(@Param("name") String name, @Param("gender") Integer gender);
```

**动态 SQL**：根据条件动态拼接 SQL。比如"员工搜索"功能，姓名、性别、入职日期都是**可选**的筛选条件：

```xml
<select id="list" resultType="com.example.empmanage.pojo.Emp">
    select * from emp
    <where> <!-- 自动处理 and、自动去掉多余的 and，没有条件时不生成 where -->
        <if test="name != null and name != ''">
            name like concat('%', #{name}, '%')
        </if>
        <if test="gender != null">
            and gender = #{gender}
        </if>
        <if test="begin != null and end != null">
            and entry_date between #{begin} and #{end}
        </if>
    </where>
    order by update_time desc
</select>
```

常用动态 SQL 标签：

| 标签 | 作用 |
| --- | --- |
| `<if>` | 条件判断 |
| `<where>` | 智能生成 where，去掉多余的 and / or |
| `<set>` | 用于 update，智能去掉末尾多余逗号 |
| `<foreach>` | 遍历集合，常用于批量删除、`in` 查询 |
| `<sql>` + `<include>` | 抽取、复用 SQL 片段 |

`<set>` 示例（只更新传了值的字段）：

```xml
<update id="update">
    update emp
    <set>
        <if test="name != null and name != ''"> name = #{name}, </if>
        <if test="gender != null"> gender = #{gender}, </if>
        update_time = #{updateTime}
    </set>
    where id = #{id}
</update>
```

`<foreach>` 示例（批量删除）：

```xml
<delete id="deleteByIds">
    delete from emp where id in
    <foreach collection="ids" item="id" separator="," open="(" close=")">
        #{id}
    </foreach>
</delete>
```

对应的 SQL：`delete from emp where id in (1, 2, 3)`。

### 7.6 开发辅助

- **MyBatis 日志**：开启前面配置的 `log-impl`，控制台会打印实际执行的 SQL 和参数，方便排错（上线后记得关闭）。
- **MyBatis-Plus**：在 MyBatis 基础上做增强，**单表的增删改查不用写 SQL**，继承 `BaseMapper` 就有现成的方法。很多公司在用，学会 MyBatis 后再学它会很轻松。

---

## 八、增删改查（CRUD）实战

现在把前面学到的全部串起来，完成"员工管理"的增删改查。

### 8.1 需求与表设计

接口设计（遵循 RESTful）：

| 功能 | 请求方式 | 路径 |
| --- | --- | --- |
| 条件分页查询 | GET | `/emps?page=1&pageSize=10&name=张` |
| 根据 id 查询 | GET | `/emps/{id}` |
| 新增员工 | POST | `/emps` |
| 修改员工 | PUT | `/emps` |
| 批量删除 | DELETE | `/emps/{ids}`（如 `/emps/1,2,3`） |

表结构和实体类见第七章。

### 8.2 查询：单条、列表、条件查询

**Mapper：**

```java
@Mapper
public interface EmpMapper {

    @Select("select * from emp where id = #{id}")
    Emp getById(Integer id);

    // 条件查询，SQL 写在 XML 中（见 7.5 的 list）
    List<Emp> list(String name, Integer gender, LocalDate begin, LocalDate end);
}
```

**Service：**

```java
public interface EmpService {
    Emp getById(Integer id);
}

@Service
public class EmpServiceImpl implements EmpService {

    @Autowired
    private EmpMapper empMapper;

    @Override
    public Emp getById(Integer id) {
        return empMapper.getById(id);
    }
}
```

**Controller：**

```java
@Slf4j
@RestController
@RequestMapping("/emps")
public class EmpController {

    @Autowired
    private EmpService empService;

    @GetMapping("/{id}")
    public Result<Emp> getById(@PathVariable Integer id) {
        log.info("根据id查询员工：{}", id);
        return Result.success(empService.getById(id));
    }
}
```

启动项目，用浏览器访问 <http://localhost:8080/emps/1>，就能看到员工的 JSON 数据。

### 8.3 分页查询

数据多了不可能一次性返回，需要分页。

**原理**：MySQL 用 `limit 起始索引, 每页条数`。起始索引 = `(页码 - 1) * 每页条数`。

```sql
-- 第 1 页，每页 10 条
select * from emp limit 0, 10;
-- 第 2 页
select * from emp limit 10, 10;
```

手写分页需要再写一条 `select count(*)` 查总数，比较麻烦。实际开发常用 **PageHelper** 插件：

```xml
<dependency>
    <groupId>com.github.pagehelper</groupId>
    <artifactId>pagehelper-spring-boot-starter</artifactId>
    <version>1.4.7</version>
</dependency>
```

先定义分页结果封装类：

```java
@Data
@AllArgsConstructor
public class PageResult<T> {

    private Long total;   // 总记录数
    private List<T> rows; // 当前页数据
}
```

Service 中使用：

```java
@Override
public PageResult<Emp> page(Integer page, Integer pageSize, String name, Integer gender) {
    // ① 开启分页：告诉 PageHelper 要查第几页、每页几条
    PageHelper.startPage(page, pageSize);

    // ② 正常调用查询（SQL 中不要写 limit，PageHelper 会自动拼接）
    List<Emp> list = empMapper.list(name, gender, null, null);

    // ③ 强转为 Page 对象，拿到总数和当前页数据
    Page<Emp> p = (Page<Emp>) list;
    return new PageResult<>(p.getTotal(), p.getResult());
}
```

Controller：

```java
@GetMapping
public Result<PageResult<Emp>> page(
        @RequestParam(defaultValue = "1") Integer page,
        @RequestParam(defaultValue = "10") Integer pageSize,
        String name,
        Integer gender) {
    return Result.success(empService.page(page, pageSize, name, gender));
}
```

### 8.4 新增、修改、删除

**新增：**

```java
// Mapper
@Options(useGeneratedKeys = true, keyProperty = "id") // 主键回填：插入后把自增 id 设置回 emp 对象
@Insert("insert into emp(username, name, gender, image, job, entry_date, dept_id, create_time, update_time) "
        + "values(#{username}, #{name}, #{gender}, #{image}, #{job}, #{entryDate}, #{deptId}, #{createTime}, #{updateTime})")
void insert(Emp emp);

// Service
@Override
public void save(Emp emp) {
    emp.setCreateTime(LocalDateTime.now());
    emp.setUpdateTime(LocalDateTime.now());
    empMapper.insert(emp);
}

// Controller
@PostMapping
public Result save(@Valid @RequestBody Emp emp) {
    empService.save(emp);
    return Result.success();
}
```

**修改：**

```java
// Controller
@PutMapping
public Result update(@RequestBody Emp emp) {
    empService.update(emp);
    return Result.success();
}

// Service
@Override
public void update(Emp emp) {
    emp.setUpdateTime(LocalDateTime.now());
    empMapper.update(emp); // 使用 7.5 中的动态 <set> SQL
}
```

**批量删除：**

```java
// Controller：路径 /emps/1,2,3，Spring 自动转成 List
@DeleteMapping("/{ids}")
public Result delete(@PathVariable List<Integer> ids) {
    empService.deleteByIds(ids);
    return Result.success();
}

// Mapper
void deleteByIds(List<Integer> ids); // 使用 7.5 中的 <foreach> SQL
```

至此，员工管理的增删改查全部完成，你可以用 Postman / Apifox 测试每一个接口。

### 8.5 事务管理

**事务**：一组操作，要么**全部成功**，要么**全部失败**。

经典案例：**解散部门**——删除部门的同时，要把该部门下的员工也删除。

```java
public void deleteDept(Integer id) {
    deptMapper.deleteById(id);       // ① 删除部门
    int i = 1 / 0;                   // ② 假设这里出异常了
    empMapper.deleteByDeptId(id);    // ③ 删除部门下员工（没执行）
}
```

如果没有事务：① 已经执行成功，③ 没执行，部门没了，员工却还在，**数据不一致**。

```java
@Transactional(rollbackFor = Exception.class)
public void deleteDept(Integer id) {
    deptMapper.deleteById(id);
    empMapper.deleteByDeptId(id);
}
```

- 方法**正常执行完**：自动**提交**事务。
- 方法**抛出异常**：自动**回滚**，之前的操作全部撤销。

要点：

1. `@Transactional` 通常加在 **Service 层**的方法上（业务层才知道一组操作的边界）。
2. **默认只对 `RuntimeException` 回滚**，所以建议写上 `rollbackFor = Exception.class`，让所有异常都回滚。
3. **事务失效的常见场景**：
   - 方法不是 `public`；
   - 同一个类中，一个方法**内部调用**另一个带 `@Transactional` 的方法（因为没有走代理对象）；
   - 异常被你自己 `try-catch` 吞掉了没有再抛出；
   - 数据库引擎不支持事务（如 MyISAM，应使用 InnoDB）。
4. **事务传播行为**：当事务方法 A 调用事务方法 B，B 是加入 A 的事务，还是自己开启新事务？通过 `propagation` 属性控制，默认 `REQUIRED`（有事务就加入，没有就新建）。常用的还有 `REQUIRES_NEW`（总是新建一个独立事务，比如不管主业务成不成功都要保存的操作日志）。

> 想看事务日志：在配置中设置 `logging.level.org.springframework.jdbc.support.JdbcTransactionManager: debug`。

### 8.6 文件上传与下载

员工需要上传头像，我们来实现文件上传。

前端用 `multipart/form-data` 提交表单，后端使用 `MultipartFile` 接收：

```java
@Slf4j
@RestController
public class UploadController {

    @PostMapping("/upload")
    public Result<String> upload(MultipartFile file) throws IOException {
        // 参数名 file 必须与前端表单字段名一致
        String originalName = file.getOriginalFilename();                   // 原始文件名：avatar.png
        String suffix = originalName.substring(originalName.lastIndexOf(".")); // 后缀：.png
        String newName = UUID.randomUUID() + suffix;                        // 用 UUID 重命名，避免文件名冲突覆盖

        file.transferTo(new File("D:/upload/" + newName));                  // 保存到本地磁盘
        return Result.success(newName);
    }
}
```

别忘了在配置文件调整大小限制（见 5.3）。

**存储方式的选择：**

| 方式 | 说明 |
| --- | --- |
| 本地磁盘 | 简单，但服务器重装、多台服务器时不方便，**只适合学习** |
| 对象存储（OSS） | 如阿里云 OSS、腾讯云 COS、七牛云、MinIO。**企业项目的标准做法**：文件传到云端，返回一个访问 URL，数据库里只保存这个 URL |

使用 OSS 的流程：引入云服务商 SDK → 在配置文件中配置 `endpoint`、`accessKey`、`bucket` 等（用 5.2 的 `@ConfigurationProperties` 读取）→ 调用 SDK 上传，得到 URL。具体代码可参考各云服务商的官方文档。

---

## 九、AOP 面向切面编程

### 9.1 AOP 是什么

场景：老板要求**统计每个接口的执行耗时**。最笨的方法是在每个方法里写：

```java
long begin = System.currentTimeMillis();
// ……业务代码
long end = System.currentTimeMillis();
log.info("耗时：{}ms", end - begin);
```

几百个方法每个都写一遍，**重复、侵入业务代码、难以维护**。

**AOP（Aspect Oriented Programming，面向切面编程）**就是把这类**与业务无关但很多地方都需要**的功能（日志、耗时统计、权限校验、事务）抽取出来，**统一管理，在不修改原有代码的情况下"织入"到目标方法上**。

AOP 的底层原理是**动态代理**：Spring 会为目标对象创建一个代理对象，调用方法时先经过代理，代理在目标方法的前后执行额外的逻辑，再调用真正的方法。前面的 `@Transactional` 就是基于 AOP 实现的。

先引入依赖：

```xml
<dependency>
    <groupId>org.springframework.boot</groupId>
    <artifactId>spring-boot-starter-aop</artifactId>
</dependency>
```

### 9.2 AOP 核心概念

| 概念 | 含义 | 举例 |
| --- | --- | --- |
| 连接点（JoinPoint） | 可以被 AOP 控制的方法 | 所有 Service 里的方法 |
| 切入点（Pointcut） | 你**真正选中**要增强的方法 | 某个包下的所有方法 |
| 通知（Advice） | 要执行的**增强逻辑** | 计时代码 |
| 切面（Aspect） | 通知 + 切入点的组合 | 整个"耗时统计"模块 |
| 目标对象（Target） | 被增强的对象 | `EmpServiceImpl` |

### 9.3 通知类型

```java
@Aspect  // 标识这是一个切面类
@Component // 交给 IoC 容器管理
public class DemoAspect {

    @Pointcut("execution(* com.example.empmanage.service.*.*(..))")
    public void pt() {} // 抽取公共的切入点表达式，供下面复用

    @Before("pt()")
    public void before() { log.info("目标方法执行前"); }

    @After("pt()")
    public void after() { log.info("目标方法执行后（无论是否异常）"); }

    @AfterReturning("pt()")
    public void afterReturning() { log.info("目标方法正常返回后"); }

    @AfterThrowing("pt()")
    public void afterThrowing() { log.info("目标方法抛出异常后"); }

    @Around("pt()")
    public Object around(ProceedingJoinPoint pjp) throws Throwable {
        log.info("环绕：前");
        Object result = pjp.proceed(); // 调用目标方法
        log.info("环绕：后");
        return result; // 必须返回目标方法的返回值
    }
}
```

| 通知 | 执行时机 |
| --- | --- |
| `@Before` | 目标方法前 |
| `@After` | 目标方法后，**无论是否异常**都执行 |
| `@AfterReturning` | 目标方法**正常返回**后 |
| `@AfterThrowing` | 目标方法**抛出异常**后 |
| `@Around` | **环绕**，包裹目标方法，**功能最强**，需要自己调用 `proceed()` |

> **注意**：`@Around` 必须调用 `pjp.proceed()` 才会执行目标方法，并且要把返回值 return 出去，否则调用者拿到 null。

**多个切面的执行顺序**：同一个方法被多个切面增强时，可用 `@Order(数字)` 控制，**数字越小，前置通知越先执行、后置通知越后执行**。没指定时按类名字母顺序。

### 9.4 切入点表达式

**① `execution`**：根据方法的签名匹配。

```text
execution(访问修饰符? 返回值 包名.类名.方法名(参数) throws 异常?)
```

示例：

```java
// 匹配 EmpServiceImpl 的 list 方法，参数任意
execution(public java.util.List com.example.empmanage.service.impl.EmpServiceImpl.list(..))

// 通配符：* 匹配任意单个部分，.. 匹配任意多个层级或任意个参数
execution(* com.example.empmanage.service.*.*(..)) // service 包下所有类的所有方法
execution(* com.example..*.save*(..))              // 以 save 开头的方法
```

**② `@annotation`**：匹配**加了某个自定义注解**的方法，更灵活、更精准，可以随意控制哪些方法需要被增强。

### 9.5 实战：记录操作日志 / 接口耗时

**需求**：对员工的新增、修改、删除操作记录日志（谁、什么时间、调用了哪个方法、参数、返回值、耗时）。

**第一步：自定义注解**，用来标记"需要记录日志"的方法

```java
@Target(ElementType.METHOD)         // 只能用在方法上
@Retention(RetentionPolicy.RUNTIME) // 运行时有效
public @interface Log {
}
```

**第二步：编写切面**

```java
@Slf4j
@Aspect
@Component
public class LogAspect {

    @Around("@annotation(com.example.empmanage.anno.Log)")
    public Object recordLog(ProceedingJoinPoint pjp) throws Throwable {
        long begin = System.currentTimeMillis();

        Object result = pjp.proceed(); // 执行目标方法

        long cost = System.currentTimeMillis() - begin;

        String className = pjp.getTarget().getClass().getName(); // 目标类名
        String methodName = pjp.getSignature().getName();        // 目标方法名
        Object[] args = pjp.getArgs();                           // 方法参数

        log.info("类：{}，方法：{}，参数：{}，返回值：{}，耗时：{}ms",
                className, methodName, Arrays.toString(args), result, cost);

        // 实际项目中，通常还会把这些信息保存到数据库的"操作日志表"里
        return result;
    }
}
```

**第三步：在需要记录的方法上加注解**

```java
@Log
@PostMapping
public Result save(@RequestBody Emp emp) { ... }

@Log
@DeleteMapping("/{ids}")
public Result delete(@PathVariable List<Integer> ids) { ... }
```

这样**业务代码一行都不用改**，仅靠一个注解就拥有了日志功能，这就是 AOP 的魅力。

---

## 十、登录校验与权限控制

### 10.1 登录流程与认证思路

没有登录校验的后台系统，任何人知道接口地址就能删除数据。我们需要：

1. 用户先通过**登录接口**提交用户名密码。
2. 服务端校验通过后，给用户一个"**身份凭证**"。
3. 之后用户每次访问其他接口，都带上这个凭证。
4. 服务端先检查凭证，**合法才放行，否则返回未登录**。

两个容易混淆的概念：

- **认证（Authentication）**：你是谁？（登录）
- **授权（Authorization）**：你能做什么？（权限，如管理员才能删除）

难点在于：**HTTP 协议是无状态的**，每次请求都是独立的，服务器不会"记住"你上次已经登录过。所以我们要借助**会话技术**。

登录接口示例：

```java
@PostMapping("/login")
public Result<String> login(@RequestBody Emp emp) {
    Emp e = empService.login(emp); // 根据用户名和密码查询
    if (e == null) {
        return Result.error("用户名或密码错误");
    }
    // 登录成功，生成令牌（见 10.3）
    ...
}
```

> **安全提示**：真实项目绝对不能明文存储密码，应使用 **BCrypt** 等算法加密存储，不能直接用 `where password = ?` 对比明文。学习阶段为了简化才使用明文。

### 10.2 会话技术

**会话**：用户打开浏览器，访问一系列接口，直到关闭浏览器，这个过程就是一次会话。会话技术就是用来在多次请求间**共享数据**（如登录状态）的。三种方案：

| 对比 | Cookie | Session | Token（令牌） |
| --- | --- | --- | --- |
| 数据存放位置 | **客户端**（浏览器） | **服务端**内存 | 客户端（令牌里自带） |
| 工作方式 | 服务器通过响应头 `Set-Cookie` 让浏览器保存，之后请求自动携带 | 服务器为每个用户创建 Session，把 `JSESSIONID` 通过 Cookie 发给浏览器 | 服务器生成令牌返回，客户端自己保存并在请求头携带 |
| 优点 | 简单、HTTP 协议支持 | 数据存在服务端，相对安全 | **支持跨域、支持移动端、服务端不存状态、利于集群** |
| 缺点 | 移动端不能用、不能跨域、用户可禁用、不安全 | **服务器集群时需共享 Session**，有内存压力；依赖 Cookie | 需要自己实现 |

**现在的主流方案是 Token（令牌）**，特别适合前后端分离和移动端。其中最常用的就是 **JWT**。

### 10.3 JWT 令牌

**JWT（JSON Web Token）** 是一种令牌的规范。它长这样：

```text
eyJhbGciOiJIUzI1NiJ9.eyJpZCI6MSwibmFtZSI6IuW8oOS4iSJ9.xxxxxxxxxxxxxxxx
```

由 `.` 分隔成三部分：

| 部分 | 内容 | 说明 |
| --- | --- | --- |
| Header（头） | 令牌类型、签名算法（如 HS256） | Base64 编码 |
| Payload（载荷） | 自定义数据（如用户 id、过期时间） | Base64 编码 |
| Signature（签名） | 用 Header + Payload + **密钥**计算得出 | 防篡改 |

要点：

1. Header 和 Payload 只是 **Base64 编码，不是加密**，任何人都能解码看到内容，所以**不要把密码等敏感信息放进去**。
2. 签名依赖只有服务器知道的**密钥**。如果有人篡改了载荷，签名就对不上，服务器能发现，这就是 JWT 的**防篡改**机制。
3. 令牌有**过期时间**，到期后失效，要重新登录。

```xml
<dependency>
    <groupId>io.jsonwebtoken</groupId>
    <artifactId>jjwt</artifactId>
    <version>0.9.1</version>
</dependency>
<!-- JDK 9 及以上还需要下面的依赖，否则运行时可能报错 -->
<dependency>
    <groupId>javax.xml.bind</groupId>
    <artifactId>jaxb-api</artifactId>
    <version>2.3.1</version>
</dependency>
```

> 说明：jjwt 0.9.1 是目前教程里最常见的写法，简单易懂。新项目也可以使用 jjwt 0.11+ 的新 API（`Jwts.builder().signWith(key)`），思路完全一样。

工具类：

```java
public class JwtUtils {

    private static final String SECRET_KEY = "your-secret-key-please-change-it"; // 密钥，实际应放配置文件
    private static final long EXPIRE = 12 * 60 * 60 * 1000L; // 12 小时

    /** 生成令牌 */
    public static String generate(Map<String, Object> claims) {
        return Jwts.builder()
                .setClaims(claims)                                       // 载荷：自定义数据
                .setExpiration(new Date(System.currentTimeMillis() + EXPIRE)) // 过期时间
                .signWith(SignatureAlgorithm.HS256, SECRET_KEY)          // 算法 + 密钥
                .compact();
    }

    /** 解析令牌：令牌被篡改或过期，会抛出异常 */
    public static Claims parse(String token) {
        return Jwts.parser()
                .setSigningKey(SECRET_KEY)
                .parseClaimsJws(token)
                .getBody();
    }
}
```

登录成功后签发令牌：

```java
Map<String, Object> claims = new HashMap<>();
claims.put("id", e.getId());
claims.put("username", e.getUsername());
String token = JwtUtils.generate(claims);
return Result.success(token);
```

前端拿到令牌后保存（如 localStorage），**之后每次请求都在请求头里带上**：

```http
Authorization: Bearer eyJhbGciOiJIUzI1NiJ9....
```

### 10.4 过滤器 Filter

现在的问题是：**如何统一拦截所有请求，检查令牌？** 总不能每个接口都写一遍校验代码。Web 开发有两种统一拦截的技术，先看 **Filter（过滤器）**。

Filter 是 **JavaWeb 三大组件（Servlet、Filter、Listener）之一**，可以在请求到达资源之前和响应返回之后进行拦截处理。

```java
@Slf4j
@WebFilter(urlPatterns = "/*") // 拦截所有请求
public class LoginCheckFilter implements Filter {

    @Override
    public void doFilter(ServletRequest servletRequest, ServletResponse servletResponse,
                         FilterChain chain) throws IOException, ServletException {
        HttpServletRequest req = (HttpServletRequest) servletRequest;
        HttpServletResponse resp = (HttpServletResponse) servletResponse;

        // 1. 获取请求路径
        String url = req.getRequestURL().toString();

        // 2. 登录请求直接放行
        if (url.contains("login")) {
            chain.doFilter(req, resp);
            return;
        }

        // 3. 获取请求头中的令牌
        String token = req.getHeader("Authorization");

        // 4. 令牌不存在，返回未登录
        if (token == null || token.isEmpty()) {
            resp.setStatus(401);
            return;
        }

        // 5. 解析令牌，失败则返回未登录
        try {
            JwtUtils.parse(token);
        } catch (Exception e) {
            resp.setStatus(401);
            return;
        }

        // 6. 校验通过，放行
        chain.doFilter(req, resp);
    }
}
```

```java
@ServletComponentScan
@SpringBootApplication
public class EmpManageApplication { ... }
```

**执行流程**：请求 → Filter（放行前逻辑）→ `chain.doFilter()` → Controller → 响应 → Filter（放行后逻辑）。**不调用 `chain.doFilter()`，请求就被拦在这里了。**

### 10.5 拦截器 Interceptor

**Interceptor（拦截器）** 是 **Spring 框架**提供的，作用与 Filter 类似，更贴合 Spring。

```java
@Component
public class LoginCheckInterceptor implements HandlerInterceptor {

    // 目标方法执行【前】调用；返回 true 放行，false 拦截
    @Override
    public boolean preHandle(HttpServletRequest req, HttpServletResponse resp, Object handler) {
        String token = req.getHeader("Authorization");
        if (token == null || token.isEmpty()) {
            resp.setStatus(401);
            return false;
        }
        try {
            JwtUtils.parse(token);
        } catch (Exception e) {
            resp.setStatus(401);
            return false;
        }
        return true;
    }

    // 目标方法执行【后】、视图渲染前调用（前后端分离项目中基本不用）
    @Override
    public void postHandle(HttpServletRequest req, HttpServletResponse resp, Object handler, ModelAndView mv) {}

    // 整个请求【完成后】调用，可用于清理资源
    @Override
    public void afterCompletion(HttpServletRequest req, HttpServletResponse resp, Object handler, Exception ex) {}
}
```

**注册拦截器并指定拦截路径：**

```java
@Configuration
public class WebConfig implements WebMvcConfigurer {

    @Autowired
    private LoginCheckInterceptor loginCheckInterceptor;

    @Override
    public void addInterceptors(InterceptorRegistry registry) {
        registry.addInterceptor(loginCheckInterceptor)
                .addPathPatterns("/**")      // 拦截所有
                .excludePathPatterns("/login"); // 登录接口不拦截
    }
}
```

### 10.6 Filter 与 Interceptor 的区别

| 对比 | Filter | Interceptor |
| --- | --- | --- |
| 所属规范 | **Servlet 规范**（JavaWeb） | **Spring 框架** |
| 拦截范围 | 所有请求（包括静态资源） | 只拦截进入 Spring MVC 的请求 |
| 执行时机 | **先**执行（在 DispatcherServlet 之前） | **后**执行（在 DispatcherServlet 之后、Controller 之前） |
| 能否使用 Spring 的 Bean | 较麻烦 | **很方便**（本身就是 Bean） |
| 路径配置 | `urlPatterns` | `addPathPatterns` / `excludePathPatterns` |

完整请求链路：

```text
请求 → Filter → DispatcherServlet → Interceptor.preHandle → Controller
响应 ← Filter ← DispatcherServlet ← Interceptor.postHandle / afterCompletion ← Controller
```

选哪个？两者都能做登录校验，**在 Spring Boot 项目中更推荐 Interceptor**，使用 Spring 的功能更方便。

### 10.7 实战：登录 + Token 校验

把以上内容串起来，完整流程：

1. 用户 `POST /login` 提交用户名密码。
2. 服务端校验成功，生成 JWT 返回。
3. 前端保存 JWT，后续请求头带上 `Authorization`。
4. 拦截器拦截所有请求（`/login` 除外），解析 JWT，失败返回 401，成功放行。
5. 前端收到 401，跳转回登录页。

**进阶：在后续代码中获取"当前登录用户"。** 比如新增员工时需要记录"操作人"。可以在拦截器里解析出用户 id，保存到 `ThreadLocal`：

```java
public class CurrentHolder {

    private static final ThreadLocal<Integer> HOLDER = new ThreadLocal<>();

    public static void set(Integer id) { HOLDER.set(id); }

    public static Integer get() { return HOLDER.get(); }

    public static void remove() { HOLDER.remove(); } // 必须清理，否则可能内存泄漏
}
```

- `preHandle` 里解析令牌后：`CurrentHolder.set(userId)`。
- 任意位置都能 `CurrentHolder.get()` 拿到当前用户。
- `afterCompletion` 里：`CurrentHolder.remove()`。

`ThreadLocal` 的特点是**为每个线程提供独立的存储空间**，而每个请求由一个独立的线程处理，因此不同用户之间的数据互不干扰。

### 10.8 Spring Security 简介

如果系统需要**复杂的权限控制**（角色、菜单权限、接口权限、OAuth2 第三方登录、防止 CSRF 攻击等），自己用拦截器实现会比较吃力。这时可以使用 **Spring Security**——Spring 官方的安全框架，提供了认证、授权、密码加密（BCrypt）、会话管理等完整的方案。

- 简单后台管理系统：**JWT + 拦截器**足够。
- 角色权限、企业级系统：考虑 **Spring Security**（或 Sa-Token、Shiro 等国内框架）。

Spring Security 学习曲线较陡，建议先把本文内容掌握，再单独深入。

---

## 十一、日志与测试

### 11.1 日志

前面我们用 `System.out.println` 或 `log.info` 输出信息。正式项目**一律使用日志框架**，而不是 `println`，因为日志可以：控制级别、输出到文件、自动按天滚动、带上时间 / 线程 / 类名等信息。

Spring Boot 默认使用 **SLF4J（日志门面）+ Logback（具体实现）**，无需额外引入依赖。

使用方式：

```java
@Slf4j // Lombok 自动生成：private static final Logger log = ...
@RestController
public class EmpController {

    @GetMapping("/emps/{id}")
    public Result getById(@PathVariable Integer id) {
        log.info("查询员工，id = {}", id); // {} 是占位符，比字符串拼接性能好
        try {
            ...
        } catch (Exception e) {
            log.error("查询员工失败", e); // 带上异常堆栈
        }
    }
}
```

**日志级别**（从低到高）：

| 级别 | 用途 |
| --- | --- |
| `trace` | 最详细的追踪信息 |
| `debug` | 调试信息，开发阶段使用 |
| `info` | 重要的运行信息（**默认级别**） |
| `warn` | 警告，可能有问题 |
| `error` | 错误，需要处理 |

设置某个级别后，**只输出该级别及更高级别**的日志。例如设置为 `info`，则 `debug` 和 `trace` 不会输出。

**把日志写入文件：**

```yaml
logging:
  file:
    name: logs/emp-manage.log       # 日志文件路径
  logback:
    rollingpolicy:
      max-file-size: 10MB           # 单个文件大小上限，超出后滚动生成新文件
      max-history: 30               # 保留最近 30 天
  level:
    com.example.empmanage: info
```

生产环境一定要把日志保存到文件，出问题时全靠它排查。

### 11.2 单元测试与接口测试

引入 `spring-boot-starter-test` 后（创建项目时默认已包含），就可以写测试。

**测试 Service / Mapper：**

```java
@SpringBootTest // 启动完整的 Spring 容器，可以注入任意 Bean
class EmpMapperTest {

    @Autowired
    private EmpMapper empMapper;

    @Test
    void testGetById() {
        Emp emp = empMapper.getById(1);
        Assertions.assertNotNull(emp);                  // 断言：不为 null
        Assertions.assertEquals("张三", emp.getName()); // 断言：值相等
    }
}
```

**测试 Controller（模拟 HTTP 请求）：**

```java
@SpringBootTest
@AutoConfigureMockMvc
class EmpControllerTest {

    @Autowired
    private MockMvc mockMvc;

    @Test
    void testGetById() throws Exception {
        mockMvc.perform(get("/emps/1"))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.code").value(1));
    }
}
```

常用的 JUnit 5 注解：

| 注解 | 作用 |
| --- | --- |
| `@Test` | 标记测试方法 |
| `@BeforeEach` / `@AfterEach` | 每个测试方法执行前 / 后运行 |
| `@BeforeAll` / `@AfterAll` | 所有测试前 / 后运行一次（需 static 方法） |
| `@Disabled` | 禁用某个测试 |

执行 `mvn test` 或者在 IDEA 里点击绿色三角形运行。**写测试的好处**：改了代码后一键运行，立刻知道有没有把原来的功能弄坏。

---

## 十二、常用进阶功能

下面是项目中也很常见的功能，本文只做入门介绍，建议在掌握前面内容后再逐个深入学习。

### 12.1 整合 Redis 缓存

**为什么需要缓存**：数据库在高并发下压力大、速度相对慢。**Redis** 是基于内存的键值数据库，读写速度极快。把"经常被读取、很少修改"的数据缓存到 Redis，能大幅减轻数据库压力。

引入依赖：`spring-boot-starter-data-redis`，配置：

```yaml
spring:
  data:
    redis:
      host: localhost
      port: 6379
```

使用 `StringRedisTemplate`：

```java
@Autowired
private StringRedisTemplate redisTemplate;

public void demo() {
    redisTemplate.opsForValue().set("emp:1", "张三", 30, TimeUnit.MINUTES); // 存，30分钟过期
    String name = redisTemplate.opsForValue().get("emp:1");                 // 取
}
```

```java
@Cacheable(value = "emp", key = "#id") // 先查缓存，有就直接返回，没有才执行方法并缓存结果
public Emp getById(Integer id) { ... }

@CacheEvict(value = "emp", key = "#emp.id") // 修改数据后，清除缓存
public void update(Emp emp) { ... }
```

需要提前了解的三个经典问题（先了解概念即可）：

- **缓存穿透**：查询一个**不存在**的数据，缓存和数据库都没有，每次请求都打到数据库。
- **缓存击穿**：某个**热点 key** 过期的瞬间，大量请求同时打到数据库。
- **缓存雪崩**：**大量 key 同时过期**，或 Redis 宕机，请求全部压向数据库。

### 12.2 定时任务与异步

**定时任务**：比如每天凌晨统计数据、每隔 5 分钟清理过期数据。

```java
@EnableScheduling // 在启动类或配置类上开启
@SpringBootApplication
public class EmpManageApplication { ... }

@Component
public class MyTask {

    @Scheduled(cron = "0 0 2 * * ?") // 每天凌晨 2 点
    public void clean() {
        log.info("执行清理任务");
    }
}
```

**cron 表达式**由 6 个部分组成：`秒 分 时 日 月 周`。例如 `0 0/5 * * * ?` 表示每 5 分钟执行一次。

**异步执行**：用 `@EnableAsync` 开启后，在方法上加 `@Async`，调用时会在**另一个线程**执行，不阻塞主流程（如发送邮件、短信）。

### 12.3 接口文档

前后端分离开发中，后端需要给前端提供接口文档。手写文档容易过时，所以用工具**根据代码自动生成**。

推荐 **SpringDoc OpenAPI**（Spring Boot 3 使用）或其增强的 **Knife4j**：

```xml
<dependency>
    <groupId>org.springdoc</groupId>
    <artifactId>springdoc-openapi-starter-webmvc-ui</artifactId>
    <version>2.3.0</version>
</dependency>
```

启动项目访问 <http://localhost:8080/swagger-ui.html>，就能看到所有接口，并且可以**在线调试**。再用注解补充说明：

```java
@Tag(name = "员工管理")
@RestController
public class EmpController {

    @Operation(summary = "根据id查询员工")
    @GetMapping("/emps/{id}")
    public Result getById(@Parameter(description = "员工id") @PathVariable Integer id) { ... }
}
```

> 注意：Spring Boot 3 不要使用老旧的 `springfox`（Swagger 2），它已经不再兼容。

### 12.4 自动配置原理（初识）

为什么引入一个 starter 就能直接用？秘密在 **自动配置**。

简化后的原理：

1. 启动类的 `@SpringBootApplication` 包含 `@EnableAutoConfiguration`。
2. Spring Boot 启动时，读取所有依赖 jar 包里的 `META-INF/spring/org.springframework.boot.autoconfigure.AutoConfiguration.imports` 文件（旧版本是 `spring.factories`），获得一份**自动配置类清单**。
3. 每个自动配置类上都有 **`@Conditional` 系列条件注解**，满足条件才生效。例如：
   - `@ConditionalOnClass`：**类路径中存在**某个类才生效（引入了对应依赖）。
   - `@ConditionalOnMissingBean`：容器里**没有**这个 Bean 才创建（你自己配了，就用你的）。
   - `@ConditionalOnProperty`：**配置文件**中有某个属性才生效。

所以：**你引入了 `starter-web`，类路径上有了 Tomcat 和 Spring MVC，条件满足，相关配置自动生效**；你自己定义了同类型 Bean，默认配置会"退让"，以你的为准。

**自定义 Starter**：你可以把公司内部通用功能（如统一日志、OSS 工具）封装成自己的 Starter，原理就是上面这一套——写一个自动配置类，并在 `AutoConfiguration.imports` 里注册。初学阶段了解概念即可。

### 12.5 Actuator 健康监控

引入 `spring-boot-starter-actuator` 后，访问 `/actuator/health`，会得到应用的健康状态：

```json
{"status": "UP"}
```

可用来配合运维监控系统、Kubernetes 的存活探针等。通过配置决定暴露哪些端点：

```yaml
management:
  endpoints:
    web:
      exposure:
        include: health,info,metrics
```

> **安全提醒**：生产环境不要把所有端点都暴露出来，并且应加访问控制。

---

## 十三、打包与部署

项目开发完成后，要让它在服务器上运行，供真正的用户访问。

### 13.1 项目打包

Spring Boot 因为**内嵌了 Tomcat**，可以直接打包成一个**可执行的 jar 文件**，里面包含了你的代码、所有依赖和服务器。

确保 `pom.xml` 中有这个插件（Spring Initializr 创建的项目默认就有）：

```xml
<build>
    <plugins>
        <plugin>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-maven-plugin</artifactId>
        </plugin>
    </plugins>
</build>
```

执行命令：

```bash
mvn clean package -DskipTests   # -DskipTests 跳过测试加快速度
```

成功后在 `target` 目录下得到 `emp-manage-0.0.1-SNAPSHOT.jar`，本地验证一下：

```bash
java -jar target/emp-manage-0.0.1-SNAPSHOT.jar
```

> **jar 与 war 的区别**：jar 自带服务器，`java -jar` 直接运行，是**现在的主流方式**；war 需要放进外部 Tomcat 才能运行，是传统的部署方式，现在基本只在老项目里见到。

> **常见错误**：如果提示"没有主清单属性"，通常是没有配置 `spring-boot-maven-plugin` 插件。

### 13.2 多环境配置

开发环境、测试环境、生产环境的**数据库地址、密码、端口、日志级别**往往不同。如果每次部署都手动改配置，很容易出错（比如把开发库的配置带到了线上！）。

Spring Boot 的解决方案是 **Profile（多环境配置）**。

**为每个环境创建一个配置文件：**

```text
resources
├── application.yml          # 公共配置 + 激活哪个环境
├── application-dev.yml      # 开发环境
├── application-test.yml     # 测试环境
└── application-prod.yml     # 生产环境
```

`application.yml`：

```yaml
spring:
  profiles:
    active: dev          # 当前激活 dev 环境
server:
  port: 8080             # 公共配置
```

`application-dev.yml`：

```yaml
spring:
  datasource:
    url: jdbc:mysql://localhost:3306/emp_db?...
    username: root
    password: 123456
```

`application-prod.yml`：

```yaml
spring:
  datasource:
    url: jdbc:mysql://生产数据库地址:3306/emp_db?...
    username: prod_user
    password: 生产密码
logging:
  level:
    root: warn
```

**切换环境，无需修改代码，部署时通过命令行参数指定：**

```bash
java -jar emp-manage.jar --spring.profiles.active=prod
```

**命令行参数优先级高于配置文件**，所以还可以临时覆盖任何配置：

```bash
java -jar emp-manage.jar --spring.profiles.active=prod --server.port=9090
```

**敏感信息（数据库密码、密钥）的处理建议：**

- 不要把生产密码提交到 Git 仓库。
- 可以通过**环境变量**注入：`password: ${DB_PASSWORD}`，服务器上设置 `export DB_PASSWORD=xxx`。
- 大型项目使用配置中心（如 Nacos）。

### 13.3 在服务器上部署

以常见的 **Linux（CentOS / Ubuntu）云服务器**为例。

**第一步：服务器准备**

- 购买云服务器（阿里云、腾讯云等）。
- 安装 JDK 17：

```bash
# Ubuntu 示例
sudo apt update
sudo apt install openjdk-17-jdk -y
java -version
```

- 安装并配置 MySQL，导入表结构和数据（也可使用云数据库）。
- **开放端口**：到云服务商控制台的**安全组**里放行 8080 端口（你的项目端口），服务器本身的防火墙也要放行。

**第二步：上传 jar 包**

```bash
scp target/emp-manage-0.0.1-SNAPSHOT.jar root@服务器IP:/opt/emp-manage/
```

**第三步：运行**

直接 `java -jar` 运行，一旦关闭终端程序就停了，所以要用 `nohup` **后台运行**：

```bash
cd /opt/emp-manage
nohup java -jar emp-manage-0.0.1-SNAPSHOT.jar --spring.profiles.active=prod > app.log 2>&1 &
```

解释：

- `nohup`：关闭终端后进程不退出。
- `> app.log 2>&1`：把输出（含错误）写入 `app.log`。
- 末尾 `&`：放到后台运行。

**第四步：常用运维命令**

```bash
tail -f app.log                    # 实时查看日志
ps -ef | grep emp-manage           # 查看进程，找到 PID
kill 进程PID                       # 停止项目（先温和停止；确实停不了再 kill -9）
netstat -tunlp | grep 8080         # 查看端口是否被占用
```

**第五步：验证**

浏览器或 Postman 访问 <http://服务器IP:8080/hello>，能返回结果就部署成功了。

> 更规范的做法是把项目配置成 **systemd 服务**，实现开机自启、异常自动重启。学会基础部署后可以进一步了解。

### 13.4 Docker 部署（可选）

**Docker** 把应用和它的运行环境一起打包成**镜像**，在任何装了 Docker 的机器上都能一致地运行，解决了"我电脑上能跑，服务器上跑不了"的环境问题。

在项目根目录编写 `Dockerfile`：

```dockerfile
FROM eclipse-temurin:17-jre        # 基础镜像：带 JRE 17
WORKDIR /app
COPY target/emp-manage-0.0.1-SNAPSHOT.jar app.jar
EXPOSE 8080
ENTRYPOINT ["java", "-jar", "app.jar"]
```

构建并运行：

```bash
docker build -t emp-manage:1.0 .
docker run -d -p 8080:8080 -e SPRING_PROFILES_ACTIVE=prod --name emp-manage emp-manage:1.0
```

- `-d`：后台运行。
- `-p 8080:8080`：把**服务器端口**映射到**容器端口**。
- `-e`：设置环境变量。

项目依赖 MySQL、Redis 等多个服务时，可以用 **docker-compose** 用一个 `docker-compose.yml` 文件定义并一键启动所有服务。

### 13.5 配合 Nginx 对外提供服务

直接暴露 `IP:8080` 给用户不太专业，实际上线通常会在前面放一个 **Nginx**，作为**反向代理**：

```text
用户 → Nginx（80 / 443 端口）──→ Spring Boot（8080 端口）
              │
              └──→ 前端静态文件（html / js / css）
```

Nginx 的好处：

- 用**域名**访问，不用带端口号。
- 配置 **HTTPS** 证书，加密传输。
- **前后端同域**，解决跨域问题。
- 负载均衡：多台后端服务器分担流量。
- 提供静态资源，速度快。

最简配置示例：

```nginx
server {
    listen 80;
    server_name www.yourdomain.com;

    location / {
        root /usr/share/nginx/html; # 前端静态文件
        index index.html;
    }

    location /api/ {
        proxy_pass http://127.0.0.1:8080/; # 转发到 Spring Boot
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

---

## 十四、总结与学习路线

### 14.1 知识体系回顾

回顾全文，Spring Boot 的学习主线可以概括为：

```text
创建项目 → Maven 依赖管理
      ↓
  IoC / DI（Spring 的灵魂）
      ↓
  配置文件 + Web 接口（Controller、参数、统一响应、异常、跨域）
      ↓
  三层架构 + MyBatis 操作数据库 + 事务
      ↓
  AOP（统一日志、权限等横切功能）
      ↓
  登录认证（JWT + 拦截器）
      ↓
  日志 / 测试 / 缓存 / 文档
      ↓
  打包 → 多环境配置 → 服务器 / Docker 部署
```

一张"关键注解速查表"：

| 分类 | 注解 |
| --- | --- |
| 启动 | `@SpringBootApplication` |
| 声明 Bean | `@Component` `@Controller` `@RestController` `@Service` `@Repository` `@Configuration` `@Bean` |
| 依赖注入 | `@Autowired` `@Resource` `@Qualifier` `@Primary` |
| 路由 | `@RequestMapping` `@GetMapping` `@PostMapping` `@PutMapping` `@DeleteMapping` |
| 参数 | `@RequestParam` `@PathVariable` `@RequestBody` |
| 校验 | `@Valid` `@NotNull` `@NotBlank` `@Size` |
| 异常 | `@RestControllerAdvice` `@ExceptionHandler` |
| 数据库 | `@Mapper` `@Select` `@Insert` `@Update` `@Delete` `@Options` `@Param` |
| 事务 | `@Transactional` |
| AOP | `@Aspect` `@Pointcut` `@Before` `@After` `@Around` `@AfterReturning` `@AfterThrowing` |
| 配置 | `@Value` `@ConfigurationProperties` |
| Lombok | `@Data` `@Slf4j` `@NoArgsConstructor` `@AllArgsConstructor` |

### 14.2 常见问题速查

| 现象 | 可能原因 / 解决办法 |
| --- | --- |
| **端口被占用**：`Port 8080 was already in use` | 换端口（`server.port`），或杀掉占用端口的进程 |
| **接口 404** | 类不在启动类的包或子包下；路径写错；请求方式不对 |
| **Bean 找不到**：`No qualifying bean of type` | 忘记加 `@Service` / `@Component` / `@Mapper`；类不在扫描范围内 |
| **有多个 Bean**：`expected single matching bean but found 2` | 使用 `@Primary` 或 `@Qualifier` |
| **循环依赖** | 重新设计，拆分职责 |
| **依赖报红 / 下载失败** | 刷新 Maven，检查镜像配置，删除本地仓库中损坏的包重新下载 |
| **中文乱码** | 数据库、连接 URL 统一使用 `utf8mb4` / `characterEncoding=utf8` |
| **跨域报错** | 配置 CORS 或用 Nginx 代理（见 6.7） |
| **数据库字段为 null（驼峰问题）** | 开启 `map-underscore-to-camel-case: true` |
| **事务没有回滚** | 检查是否 public、是否内部调用、异常是否被吞、是否配置 `rollbackFor` |
| **时间显示不对差 8 小时** | 设置 `spring.jackson.time-zone: GMT+8` 以及数据库连接 URL 的 `serverTimezone` |
| **jar 运行报"没有主清单属性"** | 缺少 `spring-boot-maven-plugin` |
| **服务器访问不到** | 安全组、防火墙是否放行端口；程序是否真的启动成功（看日志） |

> **学会看报错**：Spring Boot 的报错日志很长，不要被吓到。**从下往上找 `Caused by:`，最后一个 `Caused by` 通常就是根本原因**。

### 14.3 进阶方向

掌握本文内容，你已经能够独立完成一个标准的前后端分离项目的后端开发。接下来可以按兴趣和需要，向以下方向深入：

1. **Spring Security**：更完整的认证、授权体系。
2. **MyBatis-Plus**：简化单表操作，提升开发效率。
3. **MySQL 进阶**：索引、事务隔离级别、SQL 优化（这是后端面试重点）。
4. **Redis 进阶**：数据结构、持久化、分布式锁。
5. **消息队列**：RabbitMQ / Kafka，用于异步解耦、削峰填谷。
6. **Spring Cloud 微服务**：服务注册与发现（Nacos）、网关、熔断限流、分布式事务。
7. **性能与运维**：JVM 调优、Docker / K8s、CI/CD 自动化部署。
8. **源码与原理**：IoC 容器启动流程、Bean 生命周期、自动配置、AOP 代理（面试进阶）。

**最后的建议**：

- **一定要动手**。读十遍不如敲一遍，把"员工管理系统"从头到尾自己写一次，遇到的报错会让你成长最快。
- **学会读官方文档**：<https://spring.io/projects/spring-boot>。
- **养成看日志、看报错的习惯**，这是程序员最重要的能力之一。
- 学完一个阶段，**自己找一个小需求做一个项目**（博客、商城、任务管理），把知识真正用起来。

祝你学习顺利，早日成为合格的 Spring Boot 开发者！
