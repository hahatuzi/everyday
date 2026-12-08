## 一、System
  - public static void exit(int status),终止当前运行的Kava虚拟机
  - public static long currentTimeMillis(),返回当前系统的时间毫秒值形式
  - arraycopy(数据源数组，起始索引，目标数组，起始索引，拷贝个数)，数组拷贝
  ```java
  ```
## 二、Runtime
  - public static Runtime getRuntime():当前系统的运行环境对象
  - public void exit(int status):停止虚拟机
  - public int availableProcessors获取CPU的线程数
  - public long maxMemory()JVM能从系统中获取的总内存大小
  - public long totalMemory()JVM已经从系统中获取的总内存大小
  - public long freeMemory()JVM剩余内存大小
  - public Process exec(String command) 运行cmd命令
  ```java
    Runtime r1 = Runtime.getRuntime();
    r1.exit(0);
    Runtim.getRuntime().exec("shutdown -s -t 7200")
  ```
## 三、Object和Objects
  - public String toString():返回对象的字符串表示形式
  - public boolean equals(Object obj):比较两个对象是否相等
  - protected Object clone(int a):对象克隆
  - isNull():Objects的判断对象是否为空
  ```java
    
  ```