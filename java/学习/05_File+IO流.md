## 一、File
  > File对象表示路径，可以是文件，也可以是文件夹
  ### 1.1 File的三种构造方法
  - public File(String pathname):把字符串表示的路径变成File对象
  - public File(String parent, String child):把父级路径和子级路径进行拼接
  - public FIle(File parent, String child)
  ```java
  ```
  ### 1.2 File的常见成员方法
  - public boolean createNewFile():创建一个新的空文件
  - public boolean mkdir():创建单级文件夹
  - public boolean mkdirs():创建多级文件夹
  - public boolean delete():删除文件，空文件夹
  ```java
    public static void main(String[] args) throws IOException {
        File f1 = new File("D://wch//text.txt");
        boolean b = f1.createNewFile();
        System.out.println(b);
        File f2 = new File("D://wch");
        System.out.println(f2);
        // mkdirs
        File file = new File("D://wch//aaa");
        // 如果aaa是存在的，那么此时创建失败
        file.mkdirs();
    }
  ```
  ### 1.3 File的常用遍历方法
  - public File[] listFiles():获取当前路径下所有内容:null\[]
  - public static File[] listRoots():列出可用的文件系统根
  - public String[] list(FilenameFilter filter):利用文件名过滤器获取当前该路径下所有内容
  - public File[] listFiles(FileFilter filter):利用文件名过滤器获取当前该路径下所有内容
  - public File[] listFiles(FilenameFilter filter):利用文件名过滤器获取当前该路径下所有内容
  ```java
    public static void main(String[] args) throws IOException {
        File f1 = new File("D://wch//text.txt");
        boolean b = f1.createNewFile();
        System.out.println(b);
        File f2 = new File("D://wch");
        System.out.println(f2);
        File[] arr = f2.listFile(new FilenameFilter () {
          @Override
          public boolean accept (File dir, String name) {
            File src = new File(dir, name);
            return src.isFile() && name.endsWith(".txt");
          }
        })
        System.out.println(Arrays.toString(arr))
    }
  ```

## 二、I\O流
> 流是数据的"管道"，按方向分输入/输出，按单位分：字节流和字符流

| | 输入 | 输出 | 适用 |
|---|---|---|---|
| **字节流** | `InputStream`字节输入流 | `OutputStream`字节输出流 | 任何文件（图片、视频、压缩包） |
| **字符流** | `Reader`字符输入流 | `Writer`字符输出流 | 文本文件，自动处理编码 |

常用实现：`FileInputStream` / `FileOutputStream`、`FileReader` / `FileWriter`，以及**缓冲流**（`BufferedReader`、`BufferedInputStream`）提高读写效率。
  ### 2.1 FileOutputStream
  #### (1)FileOutputStream使用步骤
  - 第一步：创建字节输出流对象
  - 第二步：写数据
  - 第三步：释放资源
  ```java
    public static void main(String[] args) throws IOException {
        FileOutputStream fos = new FileOutputStream("D://wch//新建 DOC 文档.doc");
        String str = "你好";
        byte[] bytes = str.getBytes();
        fos.write(bytes);
        String wrap = "\r\n";
        byte[] byte2 = wrap.getBytes();
        fos.write(byte2);
        String str2 = "HELLO";
        byte[] byte3 = str2.getBytes();
        fos.write(byte3);
        // 释放资源
        fos.close();
    }
  ```
  #### (2)FileOutputStream写数据的3种方式
  - void write(int b):一次写一个字节数据
  - void write(byte[] b):一次写一个字节数组数据
  - void write(bte[] b, int off, int len):一次写一个字节数组的部分数据
  ```java
    FileOutputStream fos = new FileOutputStream("");
    byte[] bytes = {97,98,99,100,101};
    fos.write(bytes);
    // 3.
    fos.close();
  ```
  #### (3)换行和续写
  - 换行：windows(\r\n),Linux:(\n),Mac:(\r)
  - 续写：false为关闭续写，true为打开续写，关闭时创建对象会清空文件
  ```java
    FileOutputStream fos = new FileOutputStream(""， true);
    byte[] bytes = {97,98,99,100,101};
    fos.write(bytes);
    // 3.
    fos.close();
  ```
  ### 2.2 FileInputStream
  > 操作本地文件的字节输入流
  #### (1)FileInputStream使用步骤
  - 第一步：创建字节输入流对象
  - 第二步：读取数据
  - 第三步：释放资源
  ```java
    FileInputStream fis = new FileInputStream("");
    int b1 = fis.read();
    System.out.println((char)b1);
    fis.close();
  ```
  #### (2)字节输入流循环读取
  - read:表示读取数据，而且是读取一个数据就移动一次指针
  ```java
    FileInputStream fis = new FileInputStream("");
    int b;
    // 第一次读取
    while ((b = fis.read()) != -1) {
      // 指针向后挪一位继续读取
      System.out.println((char) b);
    }
    fis.close()
  ```
  #### (3)FileInputStream一次读多个字节
  - public int read():一次读一个字节数据
  - public int read(byte[] buffer):一次读取一个字节数组数据
  ```java
    FileInputStream fis = new FileInputStream("");
    // 规定每次读取几个字节的数据
    byte[] bytes = new byte[2];
    int len = fis.read(bytes);
    String str1 = new String(bytes, 0, len1);
    System.out.println(str1)
  ```
---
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
