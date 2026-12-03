# MySQL 知识体系总结（从入门到实战）

> 来源：微信公众号「双越 AI club」文章《前端学全栈系列：MySQL 知识体系，一篇文章学习所有 MySQL 知识点》（作者：双越，wangEditor 作者）
> 原文链接：<https://mp.weixin.qq.com/s/zzl3xyrzCAPepT6XBkg4gQ>
>
> 全文以同一个**电商系统**为示例，涉及四张核心表：`user_info`（用户）、`product`（商品）、`orders`（订单）、`order_item`（订单明细）。
> 注：原文可见内容到「索引」章节为止。

## 目录

- [第一部分：入门篇 —— 认识 MySQL](#第一部分入门篇--认识-mysql)
  - [1. 什么是数据库](#1-什么是数据库)
  - [2. 关系型数据库与 NoSQL 的区别](#2-关系型数据库与-nosql-的区别)
  - [3. 关系型数据库的三大范式与反范式设计](#3-关系型数据库的三大范式与反范式设计)
  - [4. MySQL 简介](#4-mysql-简介)
- [第二部分：环境篇 —— 安装与使用](#第二部分环境篇--安装与使用)
  - [5. Docker 安装 MySQL](#5-docker-安装-mysql)
  - [6. 连接 MySQL](#6-连接-mysql)
  - [7. 字符集与常用命令](#7-字符集与常用命令)
- [第三部分：基础应用篇 —— 数据库与表操作](#第三部分基础应用篇--数据库与表操作)
  - [8. 数据库操作](#8-数据库操作)
  - [9. 存储引擎与命名规范](#9-存储引擎与命名规范)
  - [10. 创建表与数据类型](#10-创建表与数据类型)
  - [11. 查看、修改、删除、复制表](#11-查看修改删除复制表)
- [第四部分：设计篇 —— 表结构设计](#第四部分设计篇--表结构设计)
  - [12. 表关系（一对一 / 一对多 / 多对多）](#12-表关系一对一--一对多--多对多)
  - [13. ER 图](#13-er-图)
  - [14. 设计流程与原则](#14-设计流程与原则)
- [第五部分：SQL 应用篇 —— 增删改查](#第五部分sql-应用篇--增删改查)
  - [15. 数据的插入、修改、删除](#15-数据的插入修改删除)
  - [16. 基础查询（select / where / 排序 / 分页）](#16-基础查询select--where--排序--分页)
  - [17. 聚合查询（聚合函数 / group by / having）](#17-聚合查询聚合函数--group-by--having)
  - [18. 连接查询（join）](#18-连接查询join)
  - [19. 子查询与 CTE](#19-子查询与-cte)
- [第六部分：进阶应用篇 —— 函数与索引](#第六部分进阶应用篇--函数与索引)
  - [20. MySQL 常用函数](#20-mysql-常用函数)
  - [21. 窗口函数（8.0+）](#21-窗口函数80)
  - [22. JSON 函数](#22-json-函数)
  - [23. 索引](#23-索引)
- [第七部分：实战篇 —— 常见坑与最佳实践](#第七部分实战篇--常见坑与最佳实践)
  - [24. 安全操作三大好习惯](#24-安全操作三大好习惯)
  - [25. 经典坑与高频面试点](#25-经典坑与高频面试点)
  - [26. 实战：电商系统建表全流程](#26-实战电商系统建表全流程)

---

# 第一部分：入门篇 —— 认识 MySQL

## 1. 什么是数据库

- **数据库（Database）**：按照一定结构存储和管理数据的仓库。
- **DBMS（数据库管理系统）**：管理这个仓库的软件，MySQL 就是一种 DBMS。
- **SQL（Structured Query Language）**：和数据库"对话"的语言。

**数据库 vs Excel 对比：**

| 对比项 | Excel | 数据库 |
|---|---|---|
| 数据量 | 几万行就开始卡 | 千万、上亿行依然可用 |
| 并发 | 多人同时编辑容易冲突 | 支持成千上万人同时读写 |
| 安全 | 文件复制即泄露 | 有用户和权限控制 |
| 数据一致性 | 靠人工保证 | 有事务、约束机制保证 |
| 程序调用 | 不方便 | 所有编程语言都有成熟驱动 |

## 2. 关系型数据库与 NoSQL 的区别

**关系型数据库**：数据存放在**表**里，表由**行**和**列**组成，表与表之间通过**关系**（如外键）关联。典型代表：MySQL、PostgreSQL、Oracle、SQL Server。

**常见 NoSQL**：Redis（键值型，内存存储，极快）、MongoDB（文档型，类 JSON 存储，结构灵活）。

| 对比项 | MySQL（关系型） | Redis（键值型） | MongoDB（文档型） |
|---|---|---|---|
| 数据模型 | 二维表 | key-value | JSON 文档 |
| 数据结构 | 固定，需提前设计 | 简单灵活 | 灵活，不强制 |
| 事务支持 | 完善（ACID） | 有限 | 4.0 起支持多文档事务 |
| 查询能力 | SQL，支持复杂关联查询 | 按 key 查询为主 | 语法较丰富，关联较弱 |
| 扩展方式 | 先纵向扩展，再分库分表 | 集群扩展 | 天然支持分片 |
| 典型场景 | 用户、订单、账务等核心业务 | 缓存、会话、排行榜、计数器 | 日志、内容管理、结构多变的数据 |

**电商系统搭配示例**：订单、支付等要求绝对准确的数据放 MySQL；session、排行榜放 Redis；评论、日志等结构不固定的数据可考虑 MongoDB。实际项目里它们是**搭配使用**，不是互相替代。

## 3. 关系型数据库的三大范式与反范式设计

范式是设计表结构时遵循的规范，目的是**减少数据冗余、避免数据异常**。

### 第一范式（1NF）：字段不可再分

每个字段只存一个不可拆分的值。

- ❌ 反例：`address = "北京市海淀区中关村大街 1 号"` —— 统计"每个城市多少用户"时需解析字符串。
- ✅ 正确：拆成 `province`、`city`、`detail` 多个字段。

### 第二范式（2NF）：消除部分依赖

在满足 1NF 基础上，**非主键字段必须完全依赖整个主键**（主要针对联合主键表）。

- ❌ 反例：订单明细表主键为（订单 ID + 商品 ID），却存了 `product_name`。`product_name` 只依赖 `product_id`，商品名会被重复存储、修改时要改多行。
- ✅ 正确：商品名称放在 `product` 表，明细表只存 `product_id`。

### 第三范式（3NF）：消除传递依赖

在满足 2NF 基础上，**非主键字段之间不能存在依赖**。

- ❌ 反例：订单表同时存 `user_id` 和 `user_name`，形成传递依赖，用户改名后历史订单姓名不一致。
- ✅ 正确：订单表只存 `user_id`，需要时通过关联查询获得姓名。

### 反范式设计

严格遵守范式意味着表拆得很多，查询需要大量关联，性能受影响。实际开发中经常**有意冗余**，如订单明细表冗余下单时的商品名称和价格（"快照"）——商品可能改名调价，但历史订单必须保持下单时的样子。

> **原则：先按范式设计，再根据性能和业务需要，有取舍地冗余。**

## 4. MySQL 简介

- 最早由瑞典 MySQL AB 开发，后被 Sun 收购，再被 Oracle 收购，现属 Oracle。
- 开源、免费（社区版）、性能优秀、生态成熟，互联网公司最常用的关系型数据库。
- 常见版本 **5.7** 和 **8.0**；8.0 新增窗口函数、CTE、更好的 JSON 支持，**新项目建议直接用 8.0**。
- 常见分支 **MariaDB**，由 MySQL 原作者发起，兼容大部分 MySQL 用法。

---

# 第二部分：环境篇 —— 安装与使用

## 5. Docker 安装 MySQL

Docker 安装最省事：不污染本机环境，想删就删，换版本容易。

```bash
# 1. 拉取镜像（8.0 版本）
docker pull mysql:8.0

# 2. 启动容器
docker run -d \
  --name mysql8 \
  -p 3306:3306 \
  -e MYSQL_ROOT_PASSWORD=your_password \
  -v mysql_data:/var/lib/mysql \
  mysql:8.0 \
  --character-set-server=utf8mb4 \
  --collation-server=utf8mb4_unicode_ci
```

**参数解释：**

| 参数 | 含义 |
|---|---|
| `-d` | 后台运行 |
| `--name mysql8` | 容器命名 |
| `-p 3306:3306` | 端口映射 `本机端口:容器端口` |
| `-e MYSQL_ROOT_PASSWORD=...` | 设置 root 密码（必填） |
| `-v mysql_data:/var/lib/mysql` | 数据卷挂载，**数据存到容器外**，删容器数据不丢 |
| `--character-set-server` / `--collation-server` | 默认字符集 utf8mb4 |

**容器管理命令：**

```bash
docker ps              # 查看正在运行的容器
docker stop mysql8     # 停止
docker start mysql8    # 启动
docker restart mysql8  # 重启
docker logs mysql8     # 查看日志（启动失败先看这里）
docker rm -f mysql8    # 删除容器（数据卷还在，数据不丢）
```

## 6. 连接 MySQL

**方式一：命令行**

```bash
# 进入容器内部连接
docker exec -it mysql8 mysql -u root -p

# 本机直接连接（需本机安装 mysql 客户端）
mysql -u root -p -h 127.0.0.1 -P 3306
```

参数：`-u` 用户名、`-p` 提示输密码、`-h` 主机地址、`-P`（大写）端口。

**方式二：Workbench 图形化客户端**（官方免费）：新建连接填 `127.0.0.1:3306`、用户名 `root`，Test Connection 通过即可。其他常用客户端：**Navicat**（收费）、**DBeaver**（免费，多数据库）。

**常见连接失败原因：**

- 端口没映射或被占用：检查 `docker ps` 端口映射，本机 3306 是否被其他 MySQL 占用。
- 容器未启动完成：首次启动需十几秒初始化，看到 `ready for connections` 再连。
- 认证插件问题：MySQL 8.0 默认 `caching_sha2_password`，部分旧客户端不支持，需升级客户端或改用 `mysql_native_password`。

## 7. 字符集与常用命令

**字符集**决定能存哪些字符，**排序规则（collation）**决定字符串怎么比较和排序：

- 一定要用 **utf8mb4**。MySQL 的 `utf8` 是"阉割版"只占 3 字节，**存不了 emoji 和部分生僻字**。
- 排序规则常用 `utf8mb4_general_ci` / `utf8mb4_unicode_ci`，`ci` 表示不区分大小写（`'A' = 'a'`）。

```sql
-- 查看当前字符集
show variables like 'character_set%';

-- 登录后的第一批命令
show databases;        -- 查看所有数据库
create database shop;  -- 创建数据库
use shop;              -- 切换数据库
show tables;           -- 查看当前库所有表
desc user_info;        -- 查看表结构
select version();      -- 查看 MySQL 版本
exit;                  -- 退出
```

> SQL 语句以分号 `;` 结尾。SQL 关键字不区分大小写，但**表名、库名在 Linux 下区分大小写**。

---

# 第三部分：基础应用篇 —— 数据库与表操作

MySQL 层级关系：**服务器 → 数据库 → 数据表 → 行/列**。

## 8. 数据库操作

```sql
-- 创建数据库，指定字符集和排序规则
create database shop
  default character set utf8mb4
  collate utf8mb4_unicode_ci;

-- 只有不存在时才创建（避免重复执行报错）
create database if not exists shop;

show databases;            -- 查看所有数据库
show create database shop; -- 查看创建语句

alter database shop default character set utf8mb4; -- 修改字符集

-- 删除数据库（危险！所有表和数据都会消失）
drop database shop;
drop database if exists shop;
```

> ⚠️ `drop database` 没有回收站，也没有二次确认。**生产环境执行前务必确认已备份。**

## 9. 存储引擎与命名规范

### 存储引擎

存储引擎决定数据在磁盘上**怎么存、怎么读、怎么加锁**。`show engines;` 可查看支持的引擎。

| 对比项 | InnoDB | MyISAM | Memory |
|---|---|---|---|
| 事务 | ✅ 支持 | ❌ 不支持 | ❌ 不支持 |
| 外键 | ✅ 支持 | ❌ 不支持 | ❌ 不支持 |
| 锁粒度 | 行锁（并发好） | 表锁 | 表锁 |
| 崩溃恢复 | ✅ 支持 | ❌ 较差 | 重启数据丢失 |
| 数据存放 | 磁盘 | 磁盘 | 内存 |
| 适用场景 | **绝大多数业务（默认）** | 老系统、只读场景 | 临时缓存表 |

> **结论：从 MySQL 5.5.5 起，InnoDB 是默认引擎，新项目无脑选 InnoDB 即可。**

```sql
create table demo (id int primary key) engine=InnoDB;
```

### 命名规范

1. 使用**小写字母和下划线**连接单词，如 `user_info`、`order_item`。
2. **不要使用 `-`**：`user-info` 会被理解成 `user` 减去 `info`，必须加反引号。
3. **不要使用 MySQL 关键字**：如 `order`、`group`、`desc`、`key`（订单表命名 `orders`）。
4. 名字要有意义，见名知意：`create_time` 比 `ct` 好。
5. 长度适中。

## 10. 创建表与数据类型

### 建表语法与示例

```sql
create table [if not exists] 表名 (
  字段名 数据类型 [约束] [comment '注释'],
  ...
) engine=InnoDB default charset=utf8mb4 comment='表注释';

-- 用户表
create table if not exists user_info (
  id         bigint       not null auto_increment comment '主键',
  username   varchar(50)  not null comment '用户名',
  age        tinyint      default null comment '年龄',
  city       varchar(50)  default null comment '城市',
  email      varchar(100) default null comment '邮箱',
  phone      char(11)     default null comment '手机号',
  created_at datetime     not null default current_timestamp comment '注册时间',
  primary key (id),
  unique key uk_phone (phone)
) engine=InnoDB default charset=utf8mb4 comment='用户表';
```

**字段属性：**

| 属性 | 作用 |
|---|---|
| `primary key` | 主键，唯一标识一行，不能重复、不能为空 |
| `auto_increment` | 自增，插入时不用写，自动 +1 |
| `not null` | 非空，不允许存 NULL |
| `default` | 默认值，如 `default current_timestamp` |
| `unique` | 唯一，该列不能有重复值 |
| `comment` | 注释（强烈建议写） |

### 数字类型

| 类型 | 占用字节 | 范围（有符号） | 适用场景 |
|---|---|---|---|
| `tinyint` | 1 | -128 ~ 127 | 年龄、状态、布尔值 |
| `smallint` | 2 | -32768 ~ 32767 | 较小的计数 |
| `int` | 4 | 约 ±21 亿 | 普通数值、数量 |
| `bigint` | 8 | 约 ±9.2×10¹⁸ | 主键 ID、大数据量 |
| `decimal(M,D)` | 变长 | 精确小数 | **金额** |
| `float` / `double` | 4 / 8 | 近似小数 | 科学计算（有精度误差） |

> **重点：金额必须用 `decimal`，不要用 `float` / `double`**（浮点数近似存储有精度误差）。`decimal(10,2)` 表示共 10 位数字、2 位小数，最大值 99999999.99。

### 字符串类型

| 类型 | 说明 | 适用场景 |
|---|---|---|
| `char(N)` | **定长**，不足补空格，最多 255 字符 | 手机号、身份证号、固定长度编码 |
| `varchar(N)` | **变长**，按实际长度存储 | 用户名、标题、邮箱 |
| `text` | 长文本，最大 64KB | 文章正文、备注 |
| `enum('a','b')` | 枚举，只能取列出的值 | 性别、状态（不推荐，难扩展） |
| `json` | JSON 数据（5.7+） | 结构不固定的扩展属性 |

- `char(11)` 长度固定的数据用它效率高（如 11 位手机号）。
- `varchar(50)` 长度不固定的数据用它省空间。
- 不要一律写 `varchar(255)`，长度合理有利于索引和内存使用。

### 时间类型

| 类型 | 格式 | 范围 | 说明 |
|---|---|---|---|
| `date` | 2026-11-11 | 1000-01-01 ~ 9999-12-31 | 只有日期 |
| `time` | 10:30:00 | -838:59:59 ~ 838:59:59 | 只有时间 |
| `datetime` | 2026-11-11 10:30:00 | 1000 ~ 9999 年 | 日期+时间，**与时区无关** |
| `timestamp` | 2026-11-11 10:30:00 | 1970 ~ 2038 年 | 内部存 UTC 时间戳，**随时区自动转换** |
| `year` | 2026 | 1901 ~ 2155 | 只有年份 |

> `timestamp` 范围小但随时区自动转换，适合记录"事件发生的绝对时刻"；`datetime` 范围大、不受时区影响，**日常使用更常见也更省心**。

### 选型原则

1. **够用就好**：年龄用 `tinyint` 而不是 `int`。
2. **金额用 `decimal`，主键用 `bigint`**。
3. **能用数字就不用字符串**：状态用 `tinyint` 存 0/1/2，而不是 `'paid'`。

## 11. 查看、修改、删除、复制表

```sql
-- 查看
show tables;                -- 列出当前库所有表
desc user_info;             -- 查看表结构（简洁）
show create table user_info;-- 查看完整建表语句（最详细，推荐）

-- 修改表结构：alter table
alter table user_info add column gender tinyint default 0 comment '性别 0未知 1男 2女'; -- 增加字段
alter table user_info modify column email varchar(150) default null comment '邮箱';    -- 修改类型（不改名）
alter table user_info change column gender sex tinyint default 0 comment '性别';        -- 修改字段名（可同时改类型）
alter table user_info drop column sex;                                                  -- 删除字段
```

`modify` 只改类型；`change` 可以同时改**字段名**和类型（所以后面写两次字段名）。

> ⚠️ 对**数据量很大**的表执行 `alter table` 可能锁表很久，生产环境要选业务低峰期，或使用在线 DDL 工具（如 `pt-online-schema-change`）。

```sql
-- 删除、清空、重命名、复制
drop table if exists demo;                  -- 删除表（结构和数据全部消失）
truncate table demo;                        -- 清空表（保留结构，删除所有数据）
rename table demo to demo_new;              -- 重命名
create table user_info_bak like user_info;  -- 复制表结构（不含数据）
create table user_info_bak2 as select * from user_info; -- 复制表结构和数据
```

**`drop` / `truncate` / `delete` 三者区别：**

| 对比项 | `delete from t` | `truncate table t` | `drop table t` |
|---|---|---|---|
| 作用 | 删除数据行 | 清空全表数据 | 删除整张表 |
| 表结构 | 保留 | 保留 | 删除 |
| 能否加 where | ✅ 可以 | ❌ 不可以 | ❌ 不可以 |
| 自增 ID | **不重置** | 重置为 1 | 不适用 |
| 速度 | 慢（逐行删除） | 快 | 快 |
| 能否回滚 | ✅ 事务内可回滚 | ❌ 隐式提交，不可回滚 | ❌ 不可回滚 |

---

# 第四部分：设计篇 —— 表结构设计

## 12. 表关系（一对一 / 一对多 / 多对多）

### 一对一

一个用户只有一份详细资料，一份资料只属于一个用户。如 `user_info`（常用信息）和 `user_profile`（头像、简介等不常用的大字段）。

```sql
create table user_profile (
  user_id bigint primary key comment '同时也是 user_info 的 id',
  avatar  varchar(200),
  bio     text
);
```

拆分好处：不常用的大字段独立出去，主表更小、查询更快。

### 一对多

**最常见的关系**。一个用户可以下多个订单，一个订单只属于一个用户。
做法：在"多"的一方加字段存"一"的一方的 ID，如 `orders.user_id` 指向 `user_info.id`。

### 多对多

**两张表之间无法直接表示，必须增加一张中间表（关联表）。**

```sql
create table student (id bigint primary key, name varchar(50));
create table course  (id bigint primary key, name varchar(50));

-- 中间表：每一行表示"某学生选了某课程"
create table student_course (
  id         bigint primary key auto_increment,
  student_id bigint not null,
  course_id  bigint not null,
  unique key uk_student_course (student_id, course_id)
);
```

电商例子里**订单和商品也是多对多**，所以用 `order_item`（订单明细表）作为中间表。

## 13. ER 图

**ER 图（实体关系图）**描述"有哪些实体、它们有什么属性、彼此什么关系"，设计表结构前先画 ER 图能避免返工。三个基本概念：

- **实体**：现实中的事物，对应一张表（用户、订单、商品）。
- **属性**：实体的特征，对应表的字段（用户名、年龄）。
- **关系**：实体之间的联系（"用户下订单"）。

读图方法：`||--o{` 表示一对多，如 `USER_INFO ||--o{ ORDERS` 读作：一个用户可以有零个或多个订单；一个订单属于且仅属于一个用户。

## 14. 设计流程与原则

1. **主键选择**：推荐**自增 `bigint`**。自增 ID 写入顺序递增、插入效率高、占用小；UUID 全局唯一但无序且占 36 字符，导致索引频繁分裂性能差；分布式系统可考虑雪花算法生成的有序 ID。
2. **每张表都应有主键**，且主键不要承载业务含义（不要用手机号当主键）。
3. **范式与冗余取舍**：核心数据遵守范式，查询频繁的字段适当冗余。
4. **预留通用字段**：`created_at`（创建时间）、`updated_at`（修改时间），方便排查问题。
5. **金额用 `decimal`，时间用 `datetime`，状态用数字或枚举**。
6. **给每个字段和表加注释**。

---

# 第五部分：SQL 应用篇 —— 增删改查

CRUD = Create、Read、Update、Delete。

`select` 语句整体语法：

```sql
select [distinct] 字段列表
from 表名
[join 另一张表 on 连接条件]
[where 行过滤条件]
[group by 分组字段]
[having 分组后过滤条件]
[order by 排序字段 [asc|desc]]
[limit 偏移量, 条数];
```

## 15. 数据的插入、修改、删除

### 插入数据

```sql
-- 指定字段插入（推荐，字段顺序变化也不会出错）
insert into user_info (username, age, city, email, phone)
values ('张三', 25, '北京', 'zhangsan@example.com', '13800000001');

-- 批量插入：比循环执行多条 insert 快得多
insert into user_info (username, age, city, email, phone) values
('李四', 32, '上海', null, '13800000002'),
('王五', 17, '广州', 'wangwu@example.com', '13800000003'),
('赵六', 45, '北京', null, '13800000004'),
('张小明', 28, '深圳', 'zxm@example.com', '13800000005');

-- insert ... select：把查询结果插入另一张表
insert into user_info_bak (id, username, age, city)
select id, username, age, city from user_info where city = '北京';

-- replace into：主键/唯一键冲突时，先删除旧行再插入新行
replace into product (id, name, price, stock, category)
values (1, '机械键盘 Pro', 399.00, 30, '数码');

-- on duplicate key update：存在则更新，不存在则插入（更推荐）
insert into product (id, name, price, stock, category)
values (1, '机械键盘', 299.00, 50, '数码')
on duplicate key update stock = stock + 50;
```

### 修改数据

```sql
update 表名 set 字段 = 值 [, 字段 = 值] where 条件;

-- 把张三的年龄加 1
update user_info set age = age + 1 where username = '张三';

-- 同时修改多个字段
update user_info set city = '杭州', email = 'new@example.com' where id = 2;

-- 批量调价：数码类商品全部 9 折
update product set price = price * 0.9 where category = '数码';
```

### 删除数据

```sql
delete from 表名 where 条件;

-- 删除 30 天前的未支付订单
delete from orders
where status = 'unpaid'
  and created_at < now() - interval 30 day;
```

> `delete` 逐行删除、可回滚；`truncate` 直接清空、快但不能回滚。

## 16. 基础查询（select / where / 排序 / 分页）

```sql
-- 基本用法
select * from user_info;                                 -- 查所有字段（正式代码不推荐 *）
select username, city from user_info;                    -- 查指定字段
select username as 用户名, city as 城市 from user_info;  -- 别名（as 可省略）
select distinct city from user_info;                     -- 去重
```

### where 条件

| 类别 | 用法 |
|---|---|
| 比较运算符 | `=`、`!=` / `<>`、`>` `<` `>=` `<=` |
| 范围 | `in (...)`、`not in (...)`、`between ... and ...`（包含两端） |
| 模糊查询 | `like '张%'`（% 匹配任意个字符）、`like '张_'`（_ 匹配恰好一个字符） |
| 空值判断 | `is null` / `is not null`（**不能用 `= null`，永远查不到数据**） |
| 逻辑运算 | `and`（同时满足）、`or`（满足任一）、`not` |

```sql
select * from user_info where age > 18;
select * from user_info where city in ('北京', '上海');
select * from user_info where age between 18 and 30;
select * from user_info where username like '%小%';
select * from user_info where email is null;
select * from user_info where city = '北京' and age > 30;
```

> ⚠️ **`and` 优先级高于 `or`**。`city = '北京' or city = '上海' and age > 30` 实际被理解成"北京的所有人 OR (上海且年龄>30)"。**只要 and 和 or 同时出现，一律加括号**：`where (city = '北京' or city = '上海') and age > 30`。

### 排序与分页

```sql
select * from user_info order by age;          -- 升序（asc 可省略）
select * from user_info order by age desc;     -- 降序
select * from user_info order by city, age desc; -- 多字段排序

select * from user_info order by id limit 3;      -- 前 3 条
select * from user_info order by id limit 20, 10; -- 跳过前 20 条取 10 条（第 3 页）
select * from user_info order by id limit 10 offset 20; -- 等价写法
```

**分页公式**：`limit (页码 - 1) * 每页条数, 每页条数`。分页一定要配合 `order by`，否则翻页会出现重复或遗漏。

### SQL 语句执行顺序

**SQL 的书写顺序和执行顺序不一样**：`where` 在 `select` 之前执行，所以 `where` 里不能用 `select` 定义的别名；`order by` 在 `select` 之后执行，可以使用别名。

```sql
-- ❌ 报错：where 执行时别名 name_len 还不存在
select username, char_length(username) as name_len
from user_info where name_len > 2;

-- ✅ 使用原表达式
select username, char_length(username) as name_len
from user_info where char_length(username) > 2;
```

## 17. 聚合查询（聚合函数 / group by / having）

### 聚合函数

| 函数 | 作用 |
|---|---|
| `count()` | 统计行数 |
| `sum()` | 求和 |
| `avg()` | 求平均值 |
| `max()` | 求最大值 |
| `min()` | 求最小值 |

```sql
select count(*) as 订单总数 from orders;                              -- 5
select sum(total_amount) as 总销售额 from orders where status = 'paid'; -- 1785.90
select avg(total_amount) as 平均订单金额 from orders;                  -- 374.78
```

**`count` 三种写法区别**：`count(*)` 统计所有行（含 NULL 行）；`count(1)` 与 `count(*)` 基本一致；`count(字段)` **只统计该字段不为 NULL 的行**。

> 所有聚合函数（除 `count(*)`）都会**忽略 NULL 值**。

### group by 分组

```sql
-- 统计每个用户的订单数
select user_id, count(*) as 订单数
from orders
group by user_id;

-- 统计每个月的销售额
select date_format(created_at, '%Y-%m') as 月份, sum(total_amount) as 销售额
from orders
where status = 'paid'
group by date_format(created_at, '%Y-%m');
```

> **使用 `group by` 时，`select` 后面只能出现：①分组字段；②聚合函数**。其他字段 MySQL 8.0 默认报错（`ONLY_FULL_GROUP_BY` 模式）。

### having 分组过滤

`where` 在分组**之前**过滤行，`having` 在分组**之后**过滤组（可以用聚合函数）。

```sql
-- 只统计已支付的订单，且只显示支付订单数大于 1 的用户
select user_id, count(*) as 订单数
from orders
where status = 'paid'   -- 先过滤出已支付的行
group by user_id        -- 再分组
having count(*) > 1;    -- 最后过滤分组
```

## 18. 连接查询（join）

### 内连接 inner join

**只返回两张表中能匹配上的行。**

```sql
select o.id as 订单号, u.username as 用户名, o.total_amount as 金额
from orders o
inner join user_info u on o.user_id = u.id;
```

没下过单的用户不会出现在结果里。

### 外连接 left join / right join

**`left join`：以左表为准，左表每行都保留；右表匹配不上的部分填 NULL。**

```sql
-- 所有用户及其订单，没下过单的用户也要显示
select u.username, o.id as 订单号, o.total_amount
from user_info u
left join orders o on o.user_id = u.id;

-- 经典应用：找出"从没下过单的用户"
select u.username
from user_info u
left join orders o on o.user_id = u.id
where o.id is null;
```

`right join` 与左连接相反。`A right join B` 等价于 `B left join A`，**日常开发基本只用 `left join`**。

MySQL **不支持 `full join`**，可用左连接 + 右连接 + `union` 模拟：

```sql
select * from user_info u left join orders o on o.user_id = u.id
union
select * from user_info u right join orders o on o.user_id = u.id;
```

### 其他连接

- **交叉连接（笛卡尔积）**：两表所有行两两组合，结果行数 = A 行数 × B 行数。⚠️ 忘记写 `on` 条件就会意外变成笛卡尔积，数据量大时直接拖垮数据库。
- **自连接**：一张表和自己连接，如"员工表里每个员工有上级 ID，上级也在同一张表"：

```sql
select e.name as 员工, m.name as 上级
from employee e
left join employee m on e.manager_id = m.id;
```

### 连接的细节

1. **表别名**：两表字段重名时（如都有 `id`）必须用 `o.id`、`u.id` 区分。
2. **`on` 与 `where` 的区别**（左连接）：
   - 条件写在 `on`：先过滤右表再连接，**左表的行不会丢**；
   - 条件写在 `where`：先连接再过滤整个结果，会把右表为 NULL 的行过滤掉，左连接变得像内连接。
   - **想保留左表所有行，右表的过滤条件要写在 `on` 里**（内连接中两者效果一样）。
3. **`union` 与 `union all`**：合并多个查询结果。`union` 合并后去重；`union all` 不去重，**速度更快**。

## 19. 子查询与 CTE

**子查询：在一条 SQL 里嵌套另一条 `select`。**

**按返回结果分类**：标量子查询（1 行 1 列）、列子查询（一列多行）、行子查询（一行多列）、表子查询（多行多列，当作临时表）。

```sql
-- 1. where 中的子查询：订单金额高于平均值的订单
select * from orders
where total_amount > (select avg(total_amount) from orders);

-- 2. from 中的子查询（派生表）：必须起别名
select t.user_id, t.订单数
from (
  select user_id, count(*) as 订单数 from orders group by user_id
) t
where t.订单数 > 1;

-- 3. select 中的子查询：给每个用户附带订单数
select u.username,
  (select count(*) from orders o where o.user_id = u.id) as 订单数
from user_info u;
```

### 子查询关键字

```sql
-- in：在子查询结果集中
select * from user_info where id in (select user_id from orders);

-- 比较运算符：子查询必须返回单个值
select * from product where price = (select max(price) from product);

-- exists / not exists：判断子查询是否有结果（子查询写 select 1 即可）
select * from user_info u
where exists (select 1 from orders o where o.user_id = u.id);    -- 下过单的用户
select * from user_info u
where not exists (select 1 from orders o where o.user_id = u.id); -- 没下过单的用户

-- any / all：与结果集中的"任一/所有"值比较
select * from product
where price > any (select price from product where category = '食品'); -- 比任意一个食品贵
select * from product
where price > all (select price from product where category = '食品'); -- 比所有食品都贵
```

### 进阶要点

- **相关子查询**：子查询用到外层查询的字段，要对外层每一行都执行一次；**非相关子查询**可独立运行，只执行一次。
- **子查询 vs 连接查询**：很多子查询可改写成连接，通常连接性能更好；MySQL 8.0 已做大量优化，**以可读性优先，性能有问题再用 `explain` 分析**。
- **CTE（公用表表达式，8.0+）**：用 `with ... as` 给子查询起名字，让复杂嵌套查询变清晰：

```sql
with order_cnt as (
  select user_id, count(*) as cnt from orders group by user_id
)
select u.username, c.cnt
from order_cnt c
join user_info u on u.id = c.user_id
where c.cnt > 1;
```

---

# 第六部分：进阶应用篇 —— 函数与索引

## 20. MySQL 常用函数

### 数学函数

| 函数 | 作用 | 示例 |
|---|---|---|
| `abs(x)` | 绝对值 | `abs(-5)` → 5 |
| `ceil(x)` / `floor(x)` | 向上 / 向下取整 | `ceil(3.2)` → 4 |
| `round(x, d)` | 四舍五入保留 d 位小数 | `round(3.14159, 2)` → 3.14 |
| `mod(x, y)` | 取余 | `mod(10, 3)` → 1 |
| `pow(x, y)` | 乘方 | `pow(2, 10)` → 1024 |
| `rand()` | 0~1 随机数 | 抽奖：`select * from user_info order by rand() limit 1;` |

### 字符串函数

| 函数 | 作用 |
|---|---|
| `concat(a, b, ...)` | 拼接字符串 |
| `concat_ws(sep, a, b)` | 用分隔符拼接 |
| `length(s)` | **字节长度**（utf8mb4 下一个汉字 3 字节，`length('张三')` = 6） |
| `char_length(s)` | **字符个数**（`char_length('张三')` = 2），统计字数用它 |
| `upper(s)` / `lower(s)` | 转大写 / 小写 |
| `trim(s)` | 去掉两端空格 |
| `substring(s, pos, len)` | 截取（pos 从 1 开始） |
| `replace(s, a, b)` | 替换 |
| `left(s, n)` / `right(s, n)` | 取左边 / 右边 n 个字符 |
| `locate(sub, s)` | 子串首次出现位置 |

```sql
-- 手机号中间四位脱敏：138****0001
select concat(left(phone, 3), '****', right(phone, 4)) as 手机号 from user_info;

-- 拼接"城市-用户名"
select concat_ws('-', city, username) from user_info;
```

### 日期时间函数

| 函数 | 作用 |
|---|---|
| `now()` / `curdate()` / `curtime()` | 当前日期时间 / 日期 / 时间 |
| `date_format(d, fmt)` | 日期格式化为字符串 |
| `str_to_date(s, fmt)` | 字符串转日期 |
| `date_add(d, interval n unit)` / `date_sub(...)` | 日期加 / 减 |
| `datediff(d1, d2)` | 相差天数（d1 − d2） |
| `timestampdiff(unit, d1, d2)` | 按单位计算差值 |
| `year(d)` / `month(d)` / `day(d)` | 取年、月、日 |

常用格式符：`%Y` 四位年、`%m` 两位月、`%d` 两位日、`%H` 时、`%i` 分、`%s` 秒。

```sql
-- 查询最近 7 天的订单
select * from orders where created_at >= now() - interval 7 day;

-- 计算每位用户注册了多少天
select username, datediff(now(), created_at) as 注册天数 from user_info;

-- 查询今天下的订单（不要对字段使用函数，否则索引失效）
select * from orders
where created_at >= curdate() and created_at < curdate() + interval 1 day;
```

### 流程控制函数

```sql
-- if(条件, 真值, 假值)
select username, if(age >= 18, '成年', '未成年') as 是否成年 from user_info;

-- ifnull(值, 默认值)：值为 NULL 时用默认值
select username, ifnull(email, '未填写') as 邮箱 from user_info;

-- coalesce(a, b, c, ...)：返回第一个不为 NULL 的值
select coalesce(email, phone, '无联系方式') from user_info;

-- case when：多分支判断（统计报表中非常常用）
select username, age,
case
  when age < 18 then '未成年'
  when age < 40 then '青年'
  when age < 60 then '中年'
  else '老年'
end as 年龄段
from user_info;

-- 一条 SQL 统计各状态订单数
select
  sum(case when status = 'paid' then 1 else 0 end) as 已支付,
  sum(case when status = 'unpaid' then 1 else 0 end) as 未支付
from orders;
```

### 类型转换与加密函数

```sql
select cast('123' as unsigned);  -- 字符串转整数
select cast(now() as date);      -- 日期时间转日期
select md5('123456');            -- md5 / sha2 哈希
```

> ⚠️ **不要直接用 `md5` 存储用户密码**，太容易被彩虹表破解。正确做法：应用层使用 bcrypt、Argon2 等带盐的慢哈希算法，数据库只存哈希结果。

## 21. 窗口函数（8.0+）

**窗口函数可以在不合并行的前提下做统计**，常用于排名、累计、分组 Top N。

```sql
函数() over (partition by 分组字段 order by 排序字段)
```

- `partition by`：分组，但不像 `group by` 那样把行合并。
- `order by`：组内排序。

**三个排名函数的区别**（分数 100、90、90、80）：

| 分数 | `row_number()` | `rank()` | `dense_rank()` |
|---|---|---|---|
| 100 | 1 | 1 | 1 |
| 90 | 2 | 2 | 2 |
| 90 | 3 | 2 | 2 |
| 80 | 4 | **4**（跳号） | **3**（不跳号） |

```sql
-- 查询每个用户金额最高的那一笔订单（分组 Top N）
select * from (
  select o.*, row_number() over (partition by user_id order by total_amount desc) as rn
  from orders o
) t
where rn = 1;

-- 订单金额排行榜
select id, total_amount, rank() over (order by total_amount desc) as 排名
from orders;
```

## 22. JSON 函数

MySQL 5.7+ 支持 `json` 类型，适合存储**结构不固定的扩展属性**。

```sql
alter table product add column attrs json comment '扩展属性';

update product
set attrs = '{"颜色": "黑色", "轴体": "红轴", "标签": ["机械", "RGB"]}'
where id = 1;

-- 取 JSON 中的值
select name, json_extract(attrs, '$.颜色') from product where id = 1;
select name, attrs->'$.颜色'   from product where id = 1; -- 结果带引号："黑色"
select name, attrs->>'$.颜色'  from product where id = 1; -- 结果不带引号：黑色
```

## 23. 索引

### 索引基础

**索引（Index）是帮助 MySQL 高效获取数据的数据结构**，最好的类比是书的目录：

- **没有索引**：逐行比较（**全表扫描**）。100 万行数据可能需要几百毫秒到几秒。
- **有索引**：通过索引几次磁盘读取就能定位，通常不到 1 毫秒。

**索引的代价：**

1. 占用额外的磁盘空间。
2. **降低写入速度**：每次 `insert` / `update` / `delete` 都要同步维护索引。

> 所以不是"索引越多越好"，而是**在查询频繁的字段上建索引，且数量适中**。

### 索引类型

| 类型 | 说明 | 示例 |
|---|---|---|
| 主键索引 | 主键自动创建，不能重复、不能为空 | `primary key (id)` |
| 唯一索引 | 值不能重复（允许有 NULL） | `unique key uk_phone (phone)` |
| 普通索引 | 最基本的索引，无限制 | `index idx_city (city)` |
| 联合索引 | 多个字段组成的索引 | `index idx_city_age (city, age)` |
| 全文索引 | 用于文本关键字搜索 | `fulltext key ft_name (name)` |
| 前缀索引 | 只索引字符串的前 N 个字符 | `index idx_email (email(10))` |

### 索引的数据结构：B+ 树

InnoDB 的索引使用 **B+ 树**，关键点：

- B+ 树是**多叉平衡树**，层数很少，**百万甚至千万级数据通常只有 3~4 层**，一次查询最多读 3~4 次磁盘。
- **非叶子节点只存"目录"（键和指针）**，真实数据（或指向数据的指针）都在叶子节点。
- **叶子节点之间用链表连接**，范围查询（`between`、`>`、`<`）和排序特别高效。

**为什么用 B+ 树而不是二叉树或哈希？**

- 二叉树：数据量大时树很高，磁盘读取次数多。
- 哈希：精确查找快，但**不支持范围查询和排序**。
- B+ 树：树矮、范围查询方便，综合最优解。

### 聚簇索引与二级索引（回表 / 覆盖索引）

- **聚簇索引**：即**主键索引**，叶子节点存放**整行数据**，一张表只有一个。
- **二级索引（辅助索引）**：除主键外的索引，叶子节点只存**索引字段的值 + 主键值**，不存整行数据。
- **回表**：用二级索引查询时，若 `select` 的字段不在索引里，需拿着主键值再去聚簇索引查一次整行。
- **覆盖索引**：要查询的字段**全部都在索引里**，就不需要回表，速度更快。

```sql
-- 假设有索引 idx_city_age (city, age)
select city, age from user_info where city = '北京'; -- 覆盖索引，不回表
select * from user_info where city = '北京';          -- 需要回表
```

> 这也是不建议随便用 `select *` 的原因之一：容易错失覆盖索引的优化机会。

### 创建、查看、删除索引

```sql
create index idx_user_id on orders (user_id);       -- 创建索引
alter table orders add index idx_status (status);   -- 另一种写法
create unique index uk_email on user_info (email);  -- 唯一索引
create index idx_city_age on user_info (city, age); -- 联合索引

show index from orders;               -- 查看索引
drop index idx_status on orders;      -- 删除索引
alter table orders drop index idx_user_id;
```

### 联合索引与最左前缀原则

**联合索引按"从左到右"顺序排列，查询条件必须从最左字段开始才能用上索引。**

假设有联合索引 `idx_city_age_username (city, age, username)`：

| 查询条件 | 能否使用索引 | 原因 |
|---|---|---|
| `where city = '北京'` | ✅ | 匹配最左列 |
| `where city = '北京' and age = 25` | ✅ | 匹配前两列 |
| `where city = '北京' and age = 25 and username = '张三'` | ✅ | 全部匹配 |
| `where age = 25` | ❌ | 缺少最左列 `city` |
| `where age = 25 and username = '张三'` | ❌ | 缺少最左列 `city` |
| `where city = '北京' and username = '张三'` | ⚠️ 部分 | 只能用到 `city`，跳过了 `age` |

类比**电话簿**：先按姓排序再按名排序，知道姓就能快速定位；只知道名不知道姓，只能全翻一遍。

> **设计联合索引的建议：区分度高、经常被查询的字段放前面。**

---

# 第七部分：实战篇 —— 常见坑与最佳实践

## 24. 安全操作三大好习惯

**忘记写 `where` 是新手最常见、后果最严重的错误之一**（如 `update user_info set age = 18;` 会把所有用户年龄改成 18）。三个好习惯：

1. **先 `select`，再 `update` / `delete`**：用相同的 `where` 条件先查一遍，确认命中的行数和内容。
2. **开启安全模式**：`set sql_safe_updates = 1;` 后，没有 `where`（或没用到索引）的 `update` / `delete` 会被拒绝（报错 `Error 1175`）。
3. **重要操作放进事务里**：执行完先检查结果，没问题再 `commit`，有问题可以 `rollback`。

```sql
begin;
update user_info set age = 18;   -- 手滑了
select * from user_info;         -- 一看不对
rollback;                        -- 撤销，什么也没发生
```

## 25. 经典坑与高频面试点

| # | 坑 / 知识点 | 要点 |
|---|---|---|
| 1 | **utf8 vs utf8mb4** | MySQL 的 `utf8` 是 3 字节阉割版，存不了 emoji（插入报错 `Incorrect string value`）；必须用 utf8mb4 |
| 2 | **金额类型** | 必须 `decimal`，`float` / `double` 近似存储有精度误差（`0.1 + 0.2 = 0.30000000000000004`） |
| 3 | **`and` / `or` 优先级** | `and` 高于 `or`，混用一律加括号 |
| 4 | **NULL 判断** | 必须用 `is null`，`= null` 永远查不到数据 |
| 5 | **`not in` 遇 NULL** | 子查询结果含 NULL 时 `not in` 得到空结果；优先用 `not exists` 或 `left join ... is null` |
| 6 | **`where` vs `having`** | `where` 分组前过滤行（不能用聚合函数），`having` 分组后过滤组（可用聚合函数） |
| 7 | **`on` vs `where`（左连接）** | 右表过滤条件写在 `on` 可保留左表所有行；写在 `where` 会退化成内连接 |
| 8 | **`union` vs `union all`** | `union` 去重慢，`union all` 不去重快 |
| 9 | **`count(*)` vs `count(字段)`** | `count(*)` 统计所有行；`count(字段)` 不统计 NULL 行 |
| 10 | **`delete` / `truncate` / `drop`** | delete 逐行可回滚、自增不重置；truncate 清空快、不可回滚、自增重置；drop 连结构一起删 |
| 11 | **书写顺序 ≠ 执行顺序** | where 不能用 select 别名（先执行），order by 可以 |
| 12 | **忘记写 `on`** | 连接会变成笛卡尔积，数据量大时拖垮数据库 |
| 13 | **对索引字段使用函数** | 如 `date_format(created_at, ...)` 会导致索引失效；改用范围条件 |
| 14 | **`alter table` 大表** | 可能锁表很久，选低峰期或用 `pt-online-schema-change` |
| 15 | **密码存储** | 不要用 `md5`，用应用层 bcrypt / Argon2 带盐慢哈希 |
| 16 | **`select *`** | 正式代码不推荐，容易错失覆盖索引优化 |
| 17 | **`row_number` / `rank` / `dense_rank`** | 同分时：row_number 连续编号；rank 跳号；dense_rank 不跳号 |

## 26. 实战：电商系统建表全流程

1. **建库**：`create database shop default character set utf8mb4 collate utf8mb4_unicode_ci;`，然后 `use shop;`
2. **建四张核心表**：`user_info`（用户）、`product`（商品）、`orders`（订单）、`order_item`（订单明细，作为订单与商品多对多的中间表，并冗余下单时单价"快照"）。
3. **加索引支撑查询**：

```sql
alter table orders     add index idx_user_id (user_id);
alter table order_item add index idx_order_id (order_id);
alter table order_item add index idx_product_id (product_id);
```

4. **插入示例数据**并练习典型业务查询：

```sql
-- 每个用户金额最高的订单（窗口函数）
select * from (
  select o.*, row_number() over (partition by user_id order by total_amount desc) as rn
  from orders o
) t where rn = 1;

-- 没下过单的用户（左连接）
select u.username
from user_info u
left join orders o on o.user_id = u.id
where o.id is null;

-- 一条 SQL 统计各状态订单数（case when）
select
  sum(case when status = 'paid' then 1 else 0 end) as 已支付,
  sum(case when status = 'unpaid' then 1 else 0 end) as 未支付
from orders;

-- 每月销售额（date_format + group by）
select date_format(created_at, '%Y-%m') as 月份, sum(total_amount) as 销售额
from orders
where status = 'paid'
group by date_format(created_at, '%Y-%m');
```

5. **删数据实战**：定期清理过期订单

```sql
delete from orders
where status = 'unpaid'
  and created_at < now() - interval 30 day;
```

---

## 学习路线建议

原文建议按四个阶段顺序学习：

1. **入门**：数据库概念、范式、MySQL 简介（本文第一部分）；
2. **环境与基础**：安装、连接、库表操作、数据类型（第二、三部分）；
3. **SQL 应用**：增删改查、连接、子查询、函数、索引（第五、六部分）；
4. **进阶实战**：表结构设计、安全习惯、常见坑（第四、七部分）。

> 前两个阶段掌握后，就已经能应付大部分日常开发工作。
