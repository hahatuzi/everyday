## java基础

## 目录

1. [一、Java介绍](#一、Java介绍)
2. [二、八种基本数据类型](#二、八种基本数据类型)
3. [三、流程控制](#三、流程控制)
4. [四、数组](#四、数组)

---


## 一、Java介绍
  ### 1.1 Java 的历史

  | 年份 | 事件 |
  |---|---|
  | 1991 | Sun 公司 James Gosling 团队启动 Green 项目，最初叫 Oak，面向家电设备 |
  | 1995 | 改名 Java 正式发布，口号 **Write Once, Run Anywhere（一次编写，到处运行）** |
  | 2006 | Java 开源（OpenJDK） |
  | 2009–2010 | Oracle 收购 Sun，Java 归 Oracle 所有 |
  | 2014 | Java 8 发布：Lambda、Stream、新日期 API，至今仍有大量项目在用 |
  | 2017 起 | 改为**每半年发布一个版本**（3 月、9 月） |
  | 之后 | Java 11、17、21 是长期支持版（LTS） |

  > **版本选择**：初学者直接用 **Java 17 或 21**。公司老项目可能还在用 Java 8，但学习用新版本没有坏处，而且 `var`、`record`、文本块、switch 表达式、虚拟线程等新特性只有新版本才有。

  ### 1.2 Java 和其他语言的区别

  | 对比项 | Java | 说明 |
  |---|---|---|
  | 编译 / 解释 | 先编译成字节码，再由 JVM 解释执行 + 即时编译（JIT） | 介于 C（直接编译机器码）和 Python（解释执行）之间 |
  | 类型系统 | 静态类型、强类型 | 变量必须声明类型，编译期就能发现大量错误 |
  | 内存管理 | 垃圾回收（GC） | 不用手动 `free`，没有指针运算 |
  | 继承 | 类单继承，接口多实现 | 避免 C++ 多继承的复杂性 |
  | 跨平台 | 靠 JVM | 同一份 `.class` 可在 Windows / Linux / macOS 运行 |

  与其他语言对比：

  - **vs C / C++**：Java 无指针运算、不用手动管内存，更安全，极致性能略逊；Java 语法更简洁。
  - **vs Python**：Python 动态类型写得快；Java 静态类型更啰嗦但大型项目更好维护，运行性能通常更高。
  - **vs Go**：Go 用协程 + channel 做并发，编译成单文件；Java 用线程 + 丰富并发库，企业开发生态更庞大。
  - **vs JS / TS**：TS 类型编译后被**擦除**；Java 类型运行时**真实存在**（`instanceof` 可靠）。Java 是**多线程**模型，JS 是单线程事件循环。

  ### 1.3 JVM、JRE、JDK 三者关系

  ```
  JDK（开发工具包）
  ├── JRE（运行环境）
  │    ├── JVM（Java 虚拟机）
  │    └── 核心类库（String、集合、IO ……）
  └── 开发工具：javac（编译器）、java（运行）、jar、jdb ……
  ```

  - **JVM**：真正运行字节码的"虚拟计算机"，不同操作系统有不同实现，这是跨平台的秘密。
  - **JRE**：JVM + 标准类库，只想运行程序有它就够。
  - **JDK**：JRE + 编译器等开发工具，**写代码必须装 JDK**。

  源码到运行：`Hello.java --javac--> Hello.class（字节码）--java--> JVM 执行`

  ### 1.4 JDK 安装与第一个程序

  1. 发行版选 **Eclipse Temurin**（或 Oracle JDK、Amazon Corretto，都基于 OpenJDK），选 17 或 21。
  2. 配置环境变量 `JAVA_HOME` 指向 JDK 目录，并把 `%JAVA_HOME%\bin` 加入 `PATH`。
  3. 验证：`java -version`、`javac -version`。
  4. IDE 推荐 **IntelliJ IDEA**（社区版免费），也可 VS Code + Java 插件。

  ```java
  public class Hello {
      public static void main(String[] args) {
          System.out.println("Hello, Java!");
      }
  }
  ```

  ```bash
  javac Hello.java   # 生成 Hello.class
  java Hello         # 运行（Java 11+ 可直接 java Hello.java 一步运行）
  ```

  要点：文件名必须和 `public class` 类名一致；`main` 方法签名固定为 `public static void main(String[] args)`。

## 二、语言基础
  ### 2.1 八种基本数据类型

  | 类型 | 占用 | 范围 / 说明 | 默认值 |
  |---|---|---|---|
  | `byte` | 1 字节 | -128 ~ 127 | 0 |
  | `short` | 2 字节 | -32768 ~ 32767 | 0 |
  | `int` | 4 字节 | 约 ±21 亿，**最常用的整数类型** | 0 |
  | `long` | 8 字节 | 约 ±9.2×10¹⁸，字面量要加 `L` | 0L |
  | `float` | 4 字节 | 单精度浮点，字面量要加 `f` | 0.0f |
  | `double` | 8 字节 | 双精度浮点，**默认的小数类型** | 0.0 |
  | `char` | 2 字节 | 单个 UTF-16 字符，用单引号 `'A'` | '\u0000' |
  | `boolean` | — | `true` / `false` | false |

  **基本类型 vs 引用类型**：基本类型变量直接存**值**；引用类型（类、接口、数组、字符串）变量存的是**对象地址**，对象本身在堆内存。

  **包装类与自动装箱 / 拆箱**：集合里只能放对象，所以每个基本类型都有包装类（`Integer`、`Long`、`Double`、`Boolean`、`Character` 等）。

  ```java
  Integer a = 100;  // 自动装箱
  int b = a;        // 自动拆箱
  ```

  经典坑（包装类比较必须用 `equals`）：

  ```java
  Integer x = 127, y = 127;
  System.out.println(x == y);       // true（-128~127 有缓存）
  Integer m = 128, n = 128;
  System.out.println(m == n);       // false（超出缓存，是不同对象）
  System.out.println(m.equals(n));  // true
  ```

  **浮点精度**：`0.1 + 0.2` 得 `0.30000000000000004`，是二进制浮点通病。**金额用 `BigDecimal`，且用字符串构造**：

  ```java
  BigDecimal a = new BigDecimal("0.1");
  BigDecimal b = new BigDecimal("0.2");
  System.out.println(a.add(b));  // 0.3
  ```

  ### 2.2 变量和常量

  ```java
  int count = 10;
  count = 20;
  final double PI = 3.14159;  // final 常量，不能再赋值
  ```

  - 命名规范：变量/方法 `camelCase`，类名 `PascalCase`，常量 `UPPER_SNAKE_CASE`。
  - `var`（Java 10+）：局部变量类型推断，编译器根据右边推断类型，**依然是静态类型**（和 JS 不同，`var name = "Tom"` 后不能再赋值成整数）。

  ### 2.3 运算符与 `==` / `equals`（必考）

  ```java
  int a = 7, b = 2;
  a / b;    // 3（整数除法，舍弃小数）
  a % b;    // 1
  a / 2.0;  // 3.5
  ```

  - 基本类型：`==` 比较值。
  - 引用类型：`==` 比较**是不是同一个对象（地址）**，`equals` 比较**内容**（前提是类重写了 `equals`）。

  ```java
  String s1 = new String("hi");
  String s2 = new String("hi");
  s1 == s2;        // false
  s1.equals(s2);   // true
  ```

  ### 2.4 数据类型转换

   - **自动转换**（小 → 大，安全）：`byte → short → int → long → float → double`（`char → int`）。
   - **强制转换**（大 → 小，可能丢精度 / 溢出）：`(int) 3.99` 得 3（直接丢弃小数，不是四舍五入）；`(byte) 130` 溢出得 -126。
   - 字符串互转：`Integer.parseInt("123")`、`Double.parseDouble("3.14")`、`String.valueOf(123)`。

### 2.5 String 字符串（重点）
   1. **不可变性**：对象一旦创建内容不能改，"修改"其实是创建了新对象。
   2. **字符串常量池**：字面量相同的字符串复用同一对象，`"hello" == "hello"` 为 true，但 `== new String("hello")` 为 false。
   3. **大量拼接用 `StringBuilder`**（循环里用 `+` 会产生大量临时对象）；`StringBuffer` 是线程安全的旧版，一般用不到。
   4. **文本块（Java 15+）**：写多行字符串（JSON、SQL）很方便。

   ```java
   StringBuilder sb = new StringBuilder();
   for (int i = 0; i < 5; i++) sb.append(i).append(",");
   sb.toString();  // 0,1,2,3,4,

   String json = """
           {
             "name": "Tom",
             "age": 18
           }
           """;
   ```

   常用方法：`length()`、`trim()`（Java 11+ 推荐 `strip()`）、`toUpperCase()`、`substring(2,7)`（左闭右开）、`indexOf()`（找不到返回 -1）、`replace()`、`contains()`、`split(",")`、`String.join("-", "a","b","c")`、`String.format("姓名：%s，年龄：%d", ...)`。

  ### 2.6 注释
    > `//` 单行、`/* */` 多行、`/** */` 文档注释（Javadoc，可用 `javadoc` 命令生成 API 文档）。

## 三、流程控制

- **条件**：`if / else if / else`。注意 Java 条件必须是 `boolean`，不像 JS 可以写 `if (1)`。
- **switch**：传统写法支持 `int`、`char`、`String`、枚举（不支持 `long`/`double`/`boolean`），忘写 `break` 会穿透。**switch 表达式（Java 14+，推荐）**没有穿透问题，可直接返回值：

```java
String type = switch (day) {
    case 1, 7 -> "周末";
    case 2, 3, 4, 5, 6 -> "工作日";
    default -> "非法";
};
```

- **循环**：`while`（先判断）、`do while`（先执行一次）、`for`（次数明确）、增强 for（for-each 遍历数组/集合）。
- **跳转**：`break` 跳出当前整个循环、`continue` 跳过本次、`return` 结束方法；带标签 `break outer;` 可跳出多层循环。

## 四、数组

数组是**长度固定、元素类型相同**的有序容器。

```java
int[] a = new int[3];       // 动态初始化，元素为默认值
int[] b = {1, 2, 3};        // 静态初始化
b.length;                   // 数组是 length 属性，没有括号

int[][] matrix = {{1,2,3}, {4,5,6}};

Arrays.sort(arr);                    // 排序
Arrays.toString(arr);                // 直接打印数组是地址，要用 toString
Arrays.copyOf(arr, 5);               // 复制并扩容
```

**局限**：长度不能改变，没有添加 / 删除方法。需要动态增删时用 `ArrayList` 等集合。

---
## 五、BigInteger和
  ### 5.1 BigInteger构造方法
  - public BigInteger(int num, Random rnd),获取随机大整数，范围[0,2的num次方 -1 ]
  - public BigInteger(String val),获取指定的大整数
  - public BigInteger(String val, int redix):获取指定进制的大整数
  ### 5.2 BigInteger成员方法
  - public BigInteger add(BigInteger val):加法
  - public BigInteger subtract(BigInteger val):减法
  - public BigInteger multiply(BigInteger val):乘法
  - public BigInteger divide(BigInteger val):除法
  - public BigInteger equals(Object x):比较是否相同
## 六、BigDecima
  