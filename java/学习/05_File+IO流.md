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

## 二、I\O流之字节流
> 流是数据的"管道"，按方向分输入/输出，按单位分：字节流和字符流
> 基本流：
> 缓冲流
> 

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
  ### 2.3 JDK9的IO流中捕获异常的写法
  ```java
      FileOutputStream fos =  new FileInputStream("D://wch//新建 DOC 文档.doc");
      FileInputStream fis = new FileOutputStream("D://wch//新建 DOC 文档COPY.doc");
      try (fis; fos){
        int len;
        byte[] bytes = new bytes[1024*1024*5];
        while((len = fis.read(bytes)) != -1){
          fos.write(bytes, 0, len)
        }
      } catch(IOException e){
        e.printStackTrace();
      }
  ```
  ### 2.4 编码和解码的实现
  ```java
    String str = ""
    byte[] bytes1 = str.getBytes();
    System.out.println(Arrays.toString(bytes1));
    
    // 解码
    String str1 = new String(bytes, "GBK");
    System.out.println(str1);

  ```
---
## 三、I\O流之字符流
  ### 3.1 FileReader字符输入流
  > 字符流的底层是字节流，默认也是一个字节一个字节的读取的。如果遇到中文就会一次读取多个，GBK一次读两个字节，UTF-8一次读取三个字节
  #### (1)使用步骤
  - 第一步：创建字符输入流对象
    - public FileReader(File file):创建字符输入流关联本地文件
    - public FileReader(String pathname):创建字符输入流关联本地文件 
  - 第二步：读取数据read()
    - public int read():读取数据，读到末尾返回-1
    - public int read(char[] buffer),读取多个水，读到末尾返回-1
  - 第三步：释放资源
    - public void colse():释放资源
  ```java
    FileReader fr = new FileReader("");
    int ch;
    while((ch = fr.read()) != -1){
      System.out.println((char)ch);
    }
    fr.close();
  ```
  ### 3.2 FileWriter字符输出流
  - 第一步：创建字符输出流对象
    - public FileWriter(File file):创建字符输出流关联本地文件
    - public FileWriter(String pathname):创建字符输出流关联本地文件 
    - public FileWriter(File file, boolean append):创建字符输出流关联本地文件
    - public FileWriter(String pathname, boolean append):创建字符输出流关联本地文件
  - 第二步：写入数据read()
    - void write(int c):写入一个字符
    - void write(String str):写一个字符串
    - void write(String str, int off, int len):写一个字符串de一部分
    - void write(char[] cbuf):写入一个字符数组
    - void write(char[] cbuf， int off, int len):写入一个字符数组de一部分
  - 第三步：释放资源
    - public void colse():释放资源
  ### 3.3 字符输入流原理解析
  我 → 创建输入流对象 → 内存 → 关联文件，并创建缓冲区（长度为8192的字节数组） → 读取数据，缓冲区有数据的话优先从缓冲区读取。没有就从文件中读取并存入缓冲区一份.
  ### 3.4 字符输出流原理解析
  - public void flush():将缓冲区中的数据，刷新到本地文件中
  - publi void close():释放资源、关流
  ```java
    FileWrite fw = new FileWriter("");
    fw.write("你好");
    fw.flush();
    fw.write("nishi");
  ```
----
## 四、I\O流之缓冲流
  ### 4.1 字节缓冲流
  > 原理： 数据源 → 基本流 → 缓冲输入流 → 缓冲区 → 缓冲输出流 → 基本流 → 硬盘目的地
  - public BufferedInputStream(InputStream is):把基本流包装成高级流，提高读取数据的性能
  - public BufferedOutputStream(OutputStream os):把基本流包装成高级流，提高写出数据的性能
  
  ### 4.2 字符缓冲流
  #### (1) 字符缓冲流的构造方法
  - public BufferedReader(Reader r):字符缓冲输ru流
  - public BufferedWriter(Writer r):字符缓冲输出流
  #### (2)字符缓冲流特有的方法
  - public String readLine():读取一行数据，如果没有数据可读了，会返回null
  - public void newLine():跨平台的换行
  ### 4.3 四种拷贝方法对比
----
## 五、转换流
> 转换流是字符流和字节流之间的桥梁。
  ### 5.1 InputStreamReader
  ### 5.2 OutputStreamWriter
  ```java
    InputStreamReader isr = new InputStreamReader(new FileInputStream(""), "GBK");
    OutputStreamWriter osw = new OutputStreamWriter(new FileOutputStream(""), "UTF-8");

    int b;
    while ( (b = isr.read()) != -1){
        osw.write(b);

    }
    osw.close();
    isr.close();
  ```
## 六、序列化流和反序列化流
  ### 6.1 序列化流\对象
  > 序列化流\对象可以把java中的对象写入到本地文件中
  #### (1)构造方法
  - public ObjectOutputStream(OutputStream out):把基本流包装成高级流
  #### (2)成员方法
  - public final void writeObject(Object obj):把对象序列化到文件中
  ```java
    public class Student implement{}
    Student s1 = new Student("lisa",18);
    ObjectOutputStream oos = new ObjectOutputStream( new FileOutStream(""))
    oos.writeObject(stu);
    oos.close();
  ```
  ### 6.2 反序列化流、对象操作输入流
  #### (1)构造方法
  - public ObjectInputStream(InputStream out)
  #### (2)成员方法
  - public Object readObject():把序列化到本地文件中的对象，读取到程序中
----
## 七、打印流
  ### 7.1 PrintStream字节打印流
  #### (1)构造方法
  - public PrintStream(OutputStream/File/String)
  - public PrintStream(String fileName, charset charset)
  - public PrintStream(Outstream out, boolean autoFlush)
  - public PrintStream(Outstream out, boolean autoFlush, String encoding)
  #### (2)成员方法
  - public void write(int b):将指定的字节写出
  - public void println()：打印任意数据，自动刷新，自动换行
  - public void print()
  - public void printf(String format, Object... args)

  ```java
    PrintStream ps = new PrintStream("")
    ps.printf("")
    PrintStream ps = System.out;
    ps.println("")
  ```
  ### 7.2 PrintWriter字符打印流
  #### (1)构造方法
  - public PrintWriter(Write/File/String)
  - public PrintWriter(String fileName, CHarset charset)
  - public PrintWriter(Write, boolean autoFlush)
  - public PrintWriter(Write out, boolean autoFlus, String encoding)
  #### (2)成员方法
  -  public void write(int b):将指定的字节写出
  - public void println()：打印任意数据，自动刷新，自动换行
  - public void print()
  - public void printf(String format, Object... args)
---
## 八、压缩流、解压缩流
 > 解压缩流为读取压缩包中的文件，属于InputStream。压缩流属于OutputStream
  ### 8.1 ZipInputStream
  ### 8.2 ZipOutputStream
  ```java
    package a04generator;

    import java.io.*;
    import java.util.zip.ZipEntry;
    import java.util.zip.ZipInputStream;
    import java.util.zip.ZipOutputStream;

    public class ZipStreamDemo1 {
        public static void main(String[] args) throws IOException {
            // 创建File对象表示要压缩的文件
            File src = new File("D://wch//test.doc");
            // 创建File对象表示压缩包的位置
            File dest = new File("D://wch//");
            toZip(src, dest);
        }
        // 解压：
       public static void unzip(File src, File dest){
          // 创建解压流用来读取压缩包中的数据
          ZipInputStream zip = new ZipInputStream(new FileInputStream(src));
          // 获取压缩包中的每一个zip entry对象
          ZipEntry entry = zip.getNextEntry();
          while ((entry = zip.getNextEntry()) != null) {
            System.out.println(entry);
            if (entry.isDirectory()) {
              File file= new File(dest, entry.toString());
              file.mkdirs();
            } else {
                FileOutputStream fos = new FileOutputStream(new File(dest, entry.toString()));
              int b;
              while((b = zip.read()) != -1){
                // 写入
                fos.write(b);
              }
              fos.close();
              zip.closeEntry();
            }
          }
        }
        public static void toZip(File src, File dest) throws IOException {
            // 创建压缩流关联压缩包
            ZipOutputStream zos = new ZipOutputStream( new FileOutputStream(dest));
            // 创建ZipEntry对象，表示压缩包里面的每一个文件和文件夹
            ZipEntry entry = new ZipEntry("test.txt");
            // 把ZipEntry对象放到压缩包中
            zos.putNextEntry(entry);
            FileInputStream fis = new FileInputStream(src);
            int b;
            while((b = fis.read()) != -1){
                zos.write(b);
            }
            zos.closeEntry();
            zos.close();
        }
    }
  ```
  ### 8.2 压缩单个文件
  ```java
    public class ZipStreamDemo1 {
        public static void main(String[] args) throws IOException {
            // 创建File对象表示要压缩的文件
            File src = new File("D://wch//test.doc");
            // 创建File对象表示压缩包的位置
            File dest = new File("D://wch//");
            toZip(src, dest);
        }
        public static void toZip(File src, File dest) throws IOException {
            // 创建压缩流关联压缩包
            ZipOutputStream zos = new ZipOutputStream( new FileOutputStream(dest));
            // 创建ZipEntry对象，表示压缩包里面的每一个文件和文件夹
            ZipEntry entry = new ZipEntry("test.txt");
            // 把ZipEntry对象放到压缩包中
            zos.putNextEntry(entry);
            FileInputStream fis = new FileInputStream(src);
            int b;
            while((b = fis.read()) != -1){
                zos.write(b);
            }
            zos.closeEntry();
            zos.close();
        }
    }
  ```
  ### 8.3 压缩文件夹

## 九、Commons-IO
### 9.1 FileUtils类(文件、文件夹类)
- static void copyFile(File srcFile, File destFile)
- static void copyDirectory(File srcDir, File destDir)
- static void copyDirectoryToDirectory (File srcDir, File destDir)
- static void deleteDirectory(File directory)
- static void cleanDirectory(File directory)
- static String readFileToString(File file, Charset encoding)
- static void write(File file, CharSequence data, String encoding)

### 9.2 IOUtils类(流相关)
- public static int copy(InputStream input, OutputStream output)复制文件
- public static int copylarge(Reader input, Writer output)复制大文件
- public static String readLines(Reader input)读取数据
- public static void write(String data, Outputstream ouput)写出数据
## 十、Hutool工具包
- IOUtils
- FileUtil
  - file:FileUtil.file("D:\\","aa","bb")
  - touch:根据参数创建文件，FileUtil.touch(file)
- FileTypeUtil
- WatchMonitor
- 
