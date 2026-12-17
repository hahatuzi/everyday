# Java 知识体系总结（按 Java 知识地图顺序）

> 来源：微信公众号「双越 AI club」文章《前端学全栈系列：Java 知识体系，一篇文章学习所有 Java 知识点》（作者：双越，wangEditor 作者，2026-11-30 发布）
> 原文链接：<https://mp.weixin.qq.com/s/8D_RaRMU483v3YsuEmYAVw>
>
> 本文基于 **Java 17 / 21（LTS）**，目标不是背 API，而是建立一张完整的"知识地图"：知道 Java 有哪些模块、每个模块解决什么问题。文中多处与 TS/JS/Python 做了对比，方便有前端基础的同学理解。

## 目录（按文章末尾"Java 知识地图"顺序组织）

知识地图原文：

```
Java 基础 ──► 面向对象 ──► 集合 / 泛型 / 异常 ──► Lambda / Stream
                │                                      │
                ▼                                      ▼
            注解 / 反射 ──► Spring（IoC / DI / AOP）  I/O ──► 多线程 / 并发
                                   │
                                   ▼
                数据库 / 中间件 / 微服务 / JVM 调优
```

对应本文档章节：

- [Java 知识体系总结（按 Java 知识地图顺序）](#java-知识体系总结按-java-知识地图顺序)
  - [目录（按文章末尾"Java 知识地图"顺序组织）](#目录按文章末尾java-知识地图顺序组织)
- [第 2 站：面向对象](#第-2-站面向对象)
  - [2.1 类与对象基础](#21-类与对象基础)
  - [2.2 访问修饰符与封装](#22-访问修饰符与封装)
  - [2.3 static 关键字](#23-static-关键字)
  - [2.4 继承](#24-继承)
  - [2.5 多态（重载 vs 重写）](#25-多态重载-vs-重写)
  - [2.6 内部类](#26-内部类)
  - [2.7 枚举与 record](#27-枚举与-record)
  - [2.8 Object 类常用方法](#28-object-类常用方法)
  - [2.9 抽象类和接口](#29-抽象类和接口)
  - [2.10 包 package 与 import](#210-包-package-与-import)
- [第 3 站：集合 / 泛型 / 异常](#第-3-站集合--泛型--异常)
  - [3.1 集合体系总览](#31-集合体系总览)
  - [3.2 List / Set / Map / Queue](#32-list--set--map--queue)
  - [3.3 工具类与排序](#33-工具类与排序)
  - [3.4 泛型](#34-泛型)
- [第 4 站：Lambda / Stream / Optional](#第-4-站lambda--stream--optional)
  - [Lambda 表达式](#lambda-表达式)
  - [Optional](#optional)
- [第 5 站：I/O 输入输出](#第-5-站io-输入输出)
  - [File、Path 与 Files](#filepath-与-files)
  - [流（Stream）](#流stream)
  - [序列化](#序列化)
  - [NIO（了解）](#nio了解)
- [第 8 站：Spring（IoC / DI / AOP）](#第-8-站springioc--di--aop)
  - [依赖注入（DI）与控制反转（IoC）](#依赖注入di与控制反转ioc)
  - [AOP（面向切面编程，了解）](#aop面向切面编程了解)
- [第 9 站：数据库 / 中间件 / 微服务 / JVM 调优](#第-9-站数据库--中间件--微服务--jvm-调优)
  - [日期与时间](#日期与时间)
  - [JVM 简介（面试高频）](#jvm-简介面试高频)
  - [构建工具与依赖管理](#构建工具与依赖管理)
  - [日志与单元测试](#日志与单元测试)
  - [后续方向（知识地图的终点）](#后续方向知识地图的终点)
- [附：学习路线建议](#附学习路线建议)

---


# 第 2 站：面向对象

Java 把现实事物抽象成**类（Class）**（模板/图纸），再用类创建**对象（Object）**（具体实例）。

## 2.1 类与对象基础

```java
public class Person {
    // 成员变量（属性）
    private String name;
    private int age;

    // 构造函数：无返回值、名字与类名相同
    public Person(String name, int age) {
        this.name = name;  // this 区分同名的参数和成员变量
        this.age = age;
    }

    // 构造函数重载；this(...) 调用本类另一个构造函数
    public Person(String name) { this(name, 0); }

    // 成员方法（行为）
    public void sayHello() {
        System.out.println("我是" + name + "，今年" + age + "岁");
    }
}

Person p = new Person("张三", 20);  // new 在堆内存创建对象
p.sayHello();
```

要点：

- **默认构造函数**：一个都不写时编译器自动生成无参构造；只要写了任何一个，默认的就没有了。
- **内存模型（简化）**：局部变量和引用在**栈**，`new` 出来的对象在**堆**。
- **初始化块** `{ ... }` 每次创建对象都会执行（用得较少）。

## 2.2 访问修饰符与封装

| 修饰符 | 本类 | 同包 | 子类 | 其他包 |
|---|---|---|---|---|
| `private` | ✅ | ❌ | ❌ | ❌ |
| （默认，不写） | ✅ | ✅ | ❌ | ❌ |
| `protected` | ✅ | ✅ | ✅ | ❌ |
| `public` | ✅ | ✅ | ✅ | ✅ |

**封装**：属性设为 `private`，通过 getter / setter 访问，可在方法里加校验保护数据。实际开发中 getter / setter 通常由 IDE 或 **Lombok**（`@Data`）自动生成。

```java
public void setAge(int age) {
    if (age < 0 || age > 150) throw new IllegalArgumentException("年龄不合法");
    this.age = age;
}
```

## 2.3 static 关键字

`static` 修饰的成员属于**类本身**，不属于某个对象。

- 静态变量：所有对象共享一份；静态代码块：类第一次加载时执行一次；静态方法：用类名直接调用。
- 静态方法里**不能直接访问**非静态成员，也不能用 `this`。
- 典型用法：工具类（`Math.max()`）、常量（`static final`）、单例模式。
- `main` 方法是 `static` 的，因为 JVM 启动时还没有任何对象。

## 2.4 继承

子类通过 `extends` 继承父类，实现代码复用。

```java
public class Dog extends Animal {
    public Dog(String name) {
        super(name);  // 调用父类构造函数，必须写在第一行
    }

    @Override  // 重写父类方法，编译器会检查
    public void eat() {
        super.eat();  // 调用父类实现
        System.out.println(name + " 吃的是骨头");
    }
}
```

要点：

- 类**只能单继承**；所有类都（直接或间接）继承自 **`Object`**。
- `final` 修饰的类不能被继承（如 `String`），`final` 方法不能被重写。
- 创建子类对象时，**先执行父类构造函数，再执行子类构造函数**。

## 2.5 多态（重载 vs 重写）

**同一个行为，不同对象表现不同**。前提：继承（或实现接口）+ 方法重写 + 父类引用指向子类对象。

```java
Animal a = new Dog("旺财");  // 向上转型
a.eat();                     // 动态绑定，执行 Dog 重写后的 eat()
// a.bark();                 // 编译错误：Animal 类型看不到 bark

// Java 16+ 模式匹配
if (a instanceof Dog d) {
    d.bark();
}
```

多态的价值：面向**父类/接口**编程，运行时可替换任意子类，如 `public void feed(Animal animal)` 传 Dog、Cat 都可以。

| 对比项 | 重载（Overload） | 重写（Override） |
|---|---|---|
| 位置 | 同一个类中 | 子类与父类之间 |
| 方法名 | 相同 | 相同 |
| 参数 | **必须不同** | **必须相同** |
| 绑定时机 | 编译期 | 运行期 |

## 2.6 内部类

定义在另一个类内部的类：**成员内部类**（可访问外部类所有成员）、**静态内部类**（不依赖外部对象，使用最多）、**局部内部类**（方法里）、**匿名内部类**（一次性使用，Java 8 后大多被 Lambda 取代）。

## 2.7 枚举与 record

**枚举 `enum`**：一组固定的常量，比 `int`/`String` 更安全。

```java
public enum Status {
    PENDING("待处理"), DONE("已完成");

    private final String label;
    Status(String label) { this.label = label; }
    public String getLabel() { return label; }
}

Status.valueOf("PENDING");
for (Status st : Status.values()) {}
```

**`record`（Java 16+）**：一行代码声明**不可变数据类**，自动生成构造函数、getter、`equals`、`hashCode`、`toString`。

```java
public record Point(int x, int y) {}
Point p = new Point(1, 2);
p.x();  // 访问器没有 get 前缀
```

> **`record` 和 `HashMap` 的区别**：`record` 字段固定、有类型（编译期确定），表示"有明确结构的数据"；`HashMap` 是动态键值集合。习惯了 JS 随手写 `{ name: "Tom" }` 的话，Java 里应该用 `record` 或普通类，而不是 `HashMap`。

## 2.8 Object 类常用方法

- **`toString()`**：默认 `类名@哈希值`，通常需要重写方便打印调试。
- **`equals(Object o)`**：默认比地址，判断"内容相等"需重写。
- **`hashCode()`**：返回哈希值，用于 `HashMap` / `HashSet`。

> **重要约定：重写 `equals` 必须同时重写 `hashCode`，且 equals 相等的对象 hashCode 必须相同**，否则放进 `HashSet`/`HashMap` 会出现 bug。可用 `Objects.equals()`、`Objects.hash()` 辅助。

## 2.9 抽象类和接口

**抽象类**（`abstract`）：不能直接 `new`，作为"半成品"模板被继承；可包含抽象方法（只有声明）和普通方法。

**接口**（`interface`）：定义**行为规范**（"能做什么"），用 `implements` 实现，一个类可实现**多个**接口。接口变量默认是 `public static final` 常量；Java 8+ 支持 `default` 默认方法和 `static` 方法。

```java
public class Duck implements Flyable, Swimmable {
    @Override public void fly()  { System.out.println("鸭子飞"); }
    @Override public void swim() { System.out.println("鸭子游"); }
}
```

| 对比项 | 抽象类 | 接口 |
|---|---|---|
| 关系 | "是什么"（is-a） | "能做什么"（can-do） |
| 继承 / 实现 | 单继承 | 可多实现 |
| 成员变量 | 可以有普通变量 | 只能是常量 |
| 构造函数 | 有 | 没有 |
| 方法 | 抽象 + 普通方法 | 抽象 + default + static 方法 |

**怎么选**：优先使用接口；需要在多个子类间共享**状态（字段）和部分实现**时才用抽象类。

- **面向接口编程**：变量类型、方法参数尽量写成接口，如 `List<String> list = new ArrayList<>();`，以后换 `LinkedList` 只改右边一处。
- **函数式接口**：只有一个抽象方法的接口，可用 Lambda 实现（见第 4 站）。
- **`sealed`（Java 17+，了解）**：限制哪些类可以继承/实现，如 `public sealed interface Shape permits Circle, Square {}`。

## 2.10 包 package 与 import

- 包用来**组织类、避免重名、控制访问权限**，对应文件夹结构。命名规范：公司域名倒写、全小写，如 `com.example.demo.model`。
- `import java.util.List;` 导入单个类；`import java.util.*;` 导入整个包（不含子包）；`import static java.lang.Math.max;` 静态导入。`java.lang` 包（`String`、`Math`）无需导入。
- 两个包有同名类时其中一个要写**全限定名**（如 `java.util.Date` vs `java.sql.Date`）。
- 一个 `.java` 文件只能有一个 `public` 类，且与文件名同名（TS 一个文件可导出多个）。
- Java 9 引入 **JPMS 模块系统**（`module-info.java`），日常业务开发很少直接接触，了解即可。

---

# 第 3 站：集合 / 泛型 / 异常

## 3.1 集合体系总览

```
Collection（单列集合）
 ├── List     有序、可重复                ArrayList、LinkedList
 ├── Set      无序（或特定顺序）、不重复    HashSet、LinkedHashSet、TreeSet
 └── Queue    队列 / 双端队列             ArrayDeque、PriorityQueue

Map（键值对集合，不属于 Collection）
     HashMap、LinkedHashMap、TreeMap
```

遍历的通用方式：增强 for、Lambda 的 `forEach`、**迭代器 Iterator**（遍历时需要删除元素时用）。

> 在 for-each 里直接调 `list.remove()` 会抛 `ConcurrentModificationException`，要用迭代器的 `remove()` 或 `list.removeIf(...)`。

## 3.2 List / Set / Map / Queue

**ArrayList（动态数组）**：底层是数组，容量不够自动扩容（约 1.5 倍）；**随机访问快**（`get(i)` O(1)），中间插入/删除慢。

| 对比项 | 数组 Array | ArrayList |
|---|---|---|
| 长度 | 固定 | 可动态变化 |
| 元素类型 | 基本类型 / 引用类型 | 只能是引用类型（`int` 要用 `Integer`） |
| 功能 | 只有下标访问 | add / remove / contains 等丰富方法 |
| 获取长度 | `arr.length` | `list.size()` |

**LinkedList（双向链表）**：头尾插入/删除快，按下标访问慢；同时实现 `List` 和 `Deque`，可当队列/栈。**怎么选：绝大多数场景直接用 ArrayList；LinkedList 很少是最佳选择。**

**Set（元素不重复）**：

| 实现类 | 特点 |
|---|---|
| `HashSet` | 基于哈希表，**无序**，增删查很快 |
| `LinkedHashSet` | 在 HashSet 基础上**保持插入顺序** |
| `TreeSet` | 基于红黑树，**自动排序** |

> **去重原理**：`HashSet` 先用 `hashCode()` 定位，再用 `equals()` 判断是否真的重复。自定义类放进 Set 必须正确重写这两个方法。

**Map（键值对，键不重复）**：

| 实现类 | 特点 |
|---|---|
| `HashMap` | 最常用，无序，允许一个 `null` 键，**线程不安全** |
| `LinkedHashMap` | 保持插入顺序 |
| `TreeMap` | 按键排序 |

```java
Map<String, Integer> map = new HashMap<>();
map.put("Tom", 18);
map.put("Tom", 19);              // 键已存在，覆盖旧值
map.getOrDefault("Nobody", 0);   // 0，避免 null

for (Map.Entry<String, Integer> e : map.entrySet()) { ... }
map.forEach((k, v) -> System.out.println(k + " = " + v));
```

> **HashMap 原理（了解）**：底层是**数组 + 链表 / 红黑树**。`put` 时按 `key.hashCode()` 算数组位置，冲突用链表串起来，链表过长（≥ 8）转红黑树。

**Queue / Deque**：

```java
Queue<String> queue = new ArrayDeque<>();  // 队列：先进先出 offer / poll
Deque<Integer> stack = new ArrayDeque<>(); // 当栈用：push / pop
PriorityQueue<Integer> pq = new PriorityQueue<>(); // 优先队列，每次取最小的
```

## 3.3 工具类与排序

```java
Collections.sort(nums);   // 升序
Collections.reverse(nums);

// 不可变集合（Java 9+），修改会抛 UnsupportedOperationException
List<String> fixed = List.of("a", "b");
Map<String, Integer> m = Map.of("a", 1, "b", 2);
```

自定义排序两种方式：

1. 类实现 `Comparable`（自然顺序）：`public int compareTo(Student o) { return Integer.compare(this.score, o.score); }`
2. 传入 `Comparator`（灵活，可临时指定规则）：`students.sort(Comparator.comparingInt((Student s) -> s.score).reversed());`

> `ArrayList`、`HashMap` 都**不是线程安全**的。多线程用 `ConcurrentHashMap`、`CopyOnWriteArrayList` 等（见第 6 站）。

## 3.4 泛型

泛型让你定义类/接口/方法时使用"类型参数"，把类型检查提前到**编译期**，避免强制转换。

```java
// 泛型类：T 是类型参数
public class Box<T> {
    private T value;
    public Box(T value) { this.value = value; }
    public T get() { return value; }
}
Box<String> b1 = new Box<>("hello");

// 泛型方法：类型参数写在返回值前面
public static <T> T first(List<T> list) { return list.get(0); }

// 泛型接口
public interface Repository<T, ID> { T findById(ID id); }
```

常见类型参数命名：`T`（Type）、`E`（Element）、`K`（Key）、`V`（Value）。

**限定类型**：`<T extends Number>` 表示 T 必须是 Number 或其子类。

**通配符**：`List<? extends Number>` 上界（只能读不能写）、`List<? super Integer>` 下界（可写入 Integer）。口诀 **PECS**：Producer Extends, Consumer Super——只取数据用 `extends`，只存数据用 `super`。

**类型擦除与限制**：Java 泛型是**编译期概念**，运行时类型参数会被**擦除**。因此：不能 `new T()`、不能 `new T[]`、不能对基本类型用泛型（`List<int>` ❌ 要用 `List<Integer>`）、不能 `instanceof List<String>`。


# 第 4 站：Lambda / Stream / Optional

## Lambda 表达式

Lambda 是 Java 8 引入的**匿名函数**语法，用来简洁实现"只有一个抽象方法的接口"（**函数式接口**）。

```java
// 以前：匿名内部类
Runnable r1 = new Runnable() { public void run() { System.out.println("hi"); } };

// 现在：Lambda
Runnable r2 = () -> System.out.println("hi");

Comparator<String> c = (a, b) -> a.length() - b.length();
list.forEach(s -> System.out.println(s));
list.removeIf(s -> s.isEmpty());
```

**常用内置函数式接口**：

| 接口 | 方法 | 作用 |
|---|---|---|
| `Function<T, R>` | `R apply(T t)` | 输入 T，返回 R |
| `Predicate<T>` | `boolean test(T t)` | 判断条件 |
| `Consumer<T>` | `void accept(T t)` | 消费，无返回值 |
| `Supplier<T>` | `T get()` | 提供值，无输入 |

**方法引用**：Lambda 的更简写 `类名::方法名`，如 `list.forEach(System.out::println)`、`map(String::toUpperCase)`。

**变量捕获**：Lambda 里使用的外部局部变量必须是 **final 或事实上不可变（effectively final）**。

## Optional

容器，表示"可能有值也可能没有"，用来**避免 `NullPointerException`**。

```java
Optional<String> opt = Optional.ofNullable(getName());

String name = opt.orElse("匿名");                 // 没有值时的默认值
opt.ifPresent(n -> System.out.println(n));        // 有值才执行
String upper = opt.map(String::toUpperCase).orElse(""); // 链式处理
```

创建：`Optional.of(x)`（x 不能为 null）、`Optional.ofNullable(x)`、`Optional.empty()`。一般用作**方法返回值**，不推荐用作字段或方法参数。

---

# 第 5 站：I/O 输入输出

I/O 指程序和外部（文件、网络、控制台）之间的数据读写。

## File、Path 与 Files

`java.io.File` 是旧 API，**`java.nio.file.Path` + `Files`（NIO.2）更推荐**：

```java
Path path = Path.of("data", "a.txt");

Files.exists(path);
Files.createDirectories(path.getParent());
Files.writeString(path, "你好，Java");   // 写文件（Java 11+）
String content = Files.readString(path); // 读整个文件，默认 UTF-8
List<String> lines = Files.readAllLines(path);
Files.delete(path);

try (var stream = Files.list(Path.of("."))) {  // 遍历目录
    stream.forEach(System.out::println);
}
```

## 流（Stream）

流是数据的"管道"，按方向分输入/输出，按单位分：

| | 输入 | 输出 | 适用 |
|---|---|---|---|
| **字节流** | `InputStream`字节输入流 | `OutputStream`字节输出流 | 任何文件（图片、视频、压缩包） |
| **字符流** | `Reader`字符输入流 | `Writer`字符输出流 | 文本文件，自动处理编码 |

常用实现：`FileInputStream` / `FileOutputStream`、`FileReader` / `FileWriter`，以及**缓冲流**（`BufferedReader`、`BufferedInputStream`）提高读写效率。

```java
// 复制文件（字节流 + 缓冲 + try-with-resources）
try (var in  = new BufferedInputStream(new FileInputStream("src.jpg"));
     var out = new BufferedOutputStream(new FileOutputStream("copy.jpg"))) {
    byte[] buf = new byte[8192];
    int len;
    while ((len = in.read(buf)) != -1) out.write(buf, 0, len);
}

// 按行读取文本
try (BufferedReader br = Files.newBufferedReader(Path.of("a.txt"))) {
    String line;
    while ((line = br.readLine()) != null) System.out.println(line);
}
```

> 读写文本建议明确指定 **UTF-8**，避免乱码。

## 序列化

把对象转成字节（或 JSON 字符串）以便存储、传输：

- **Java 原生序列化**：实现 `Serializable` 接口，用 `ObjectOutputStream` 写出；`transient` 字段不参与序列化。性能和安全性都不理想，现在较少使用。
- **JSON 序列化**：实际开发主流，用 Jackson、Gson 等库，如 `new ObjectMapper().writeValueAsString(obj)`。

## NIO（了解）

NIO 提供 `Channel`、`Buffer`、`Selector`，支持**非阻塞 I/O**，一个线程可管理大量连接，是 Netty 等高性能网络框架的基础。初学者知道"传统 IO 是阻塞的、NIO 支持非阻塞"即可。

---



# 第 8 站：Spring（IoC / DI / AOP）

## 依赖注入（DI）与控制反转（IoC）

**依赖**：类 A 需要用到类 B。自己 `new` 依赖的问题：想换实现、写测试都很困难。

```java
// ❌ 耦合紧
public class OrderService {
    private UserService userService = new UserService();
}

// ✅ 控制反转：创建对象的控制权交给容器（Spring）
//    依赖注入：容器创建对象时，把依赖的对象自动传进来
@Service
public class OrderService {
    private final UserService userService;
    // 推荐：构造器注入
    public OrderService(UserService userService) {
        this.userService = userService;
    }
}
```

三种注入方式：**构造器注入（推荐）**、setter 注入、字段注入（`@Autowired` 写在字段上，简单但不利于测试）。

**极简 DI 容器原理（理解即可）**：容器创建对象后，遍历字段，发现带 `@Inject` 注解的字段就 `field.set(obj, container.getBean(field.getType()))` 从容器取对象注入。

## AOP（面向切面编程，了解）

`@Transactional`、日志、权限校验等"横切逻辑"，是通过**动态代理**（JDK Proxy 或 CGLIB）在运行时为 Bean 生成代理对象，在方法前后插入额外逻辑实现的。

---

# 第 9 站：数据库 / 中间件 / 微服务 / JVM 调优

这一站每一节都可以单独写一本书，知道"有这个东西、大概干什么用"即可。

## 日期与时间

**不要再用 `java.util.Date` 和 `SimpleDateFormat`**（可变、线程不安全、设计混乱）。Java 8 的 `java.time` 包才是正解，对象**不可变、线程安全**：

```java
LocalDate date = LocalDate.now();                        // 2026-11-12
LocalDateTime dt = LocalDateTime.of(2026, 11, 12, 10, 30);
Instant now = Instant.now();                             // 时间戳（UTC）
ZonedDateTime sg = ZonedDateTime.now(ZoneId.of("Asia/Singapore"));

LocalDate tomorrow = date.plusDays(1);
long days = ChronoUnit.DAYS.between(date, tomorrow);

DateTimeFormatter fmt = DateTimeFormatter.ofPattern("yyyy-MM-dd HH:mm:ss");
LocalDateTime parsed = LocalDateTime.parse("2026-11-12 10:30:00", fmt);
```

## JVM 简介（面试高频）

- **内存区域**：**堆（Heap）**存对象，GC 主战场；**虚拟机栈**每线程一个，存方法调用栈帧（局部变量）；**方法区 / 元空间**存类信息、常量、静态变量；还有程序计数器、本地方法栈。
- **类加载机制**：加载 → 链接（验证、准备、解析）→ 初始化；采用**双亲委派模型**。
- **垃圾回收（GC）**：常见思路有标记-清除、标记-复制、标记-整理；堆分**新生代**和**老年代**；常见收集器 G1（默认）、ZGC 等。
- **常见错误**：`OutOfMemoryError`（内存溢出）、`StackOverflowError`（栈溢出，常见于无限递归）。
- **工具入门**：`jps`、`jstack`、`jmap`、`jstat`，以及可视化的 VisualVM、JConsole。

## 构建工具与依赖管理

真实项目用构建工具管理**依赖、编译、测试、打包**：

- **Maven**：`pom.xml` 描述项目，通过"坐标"（`groupId` + `artifactId` + `version`）引入依赖，命令如 `mvn clean package`。
- **Gradle**：Groovy / Kotlin DSL 描述，更灵活，Android 开发标配。

```xml
<dependency>
    <groupId>org.springframework.boot</groupId>
    <artifactId>spring-boot-starter-web</artifactId>
    <version>3.3.0</version>
</dependency>
```

> 类比前端：Maven / Gradle ≈ `npm / pnpm`，`pom.xml` ≈ `package.json`，Maven 中央仓库 ≈ npm registry。

## 日志与单元测试

- **日志**：不要用 `System.out.println`。使用 **SLF4J**（接口）+ **Logback**（实现），支持日志级别（`TRACE / DEBUG / INFO / WARN / ERROR`）、输出到文件、滚动归档。

```java
private static final Logger log = LoggerFactory.getLogger(UserService.class);
log.info("用户登录：{}", username);
log.error("处理失败", e);
```

- **单元测试**：**JUnit 5** 是事实标准，配合 **Mockito** 模拟依赖对象。

```java
@Test
void testAdd() {
    assertEquals(3, calculator.add(1, 2));
}
```

## 后续方向（知识地图的终点）

1. **数据库**：MySQL + SQL，Java 中用 **JDBC** 访问；进而学习 **MyBatis** 或 **JPA / Hibernate**。
2. **Spring 全家桶**：**Spring Boot**（快速开发）、Spring MVC（Web）、Spring Data、Spring Security。
3. **中间件**：Redis（缓存）、消息队列（Kafka / RabbitMQ）、Nginx。
4. **微服务**：Spring Cloud、Docker、Kubernetes。
5. **进阶**：深入 JVM、并发编程（《Java 并发编程实战》）、设计模式、《Effective Java》。

---

# 附：学习路线建议

学 Java 最大的误区是"先把所有知识点学完再动手"。更好的方式是：**先建立整体地图（即本文），然后边写代码边回头查漏补缺**。

建议路径：**动手写项目**（命令行小工具 → 控制台版管理系统 → Web 项目）→ 数据库 → Spring 全家桶 → 中间件 → 微服务 → 进阶深入。

高频易错点速记：

1. 包装类比较用 `equals`，不用 `==`（-128~127 缓存陷阱）。
2. 金额用 `BigDecimal`，且用字符串构造。
3. 循环拼接字符串用 `StringBuilder`。
4. 重写 `equals` 必须同时重写 `hashCode`。
5. 遍历集合时删除元素用迭代器 `remove()` 或 `removeIf()`，不能直接 `list.remove()`。
6. 多线程共享计数用 `AtomicInteger` 或 `synchronized`。
7. 线程池用 `ThreadPoolExecutor` 显式创建，不用 `Executors`。
8. 日期时间用 `java.time`，不用 `Date` / `SimpleDateFormat`。
