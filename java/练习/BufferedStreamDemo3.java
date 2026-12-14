package a03object;

import java.io.*;

public class BufferedStreamDemo3 {
    public static void main(String[] args) throws IOException {
        long start = System.currentTimeMillis();
//        method1();
//        method2();
//        method3();
        method4();
        long end = System.currentTimeMillis();
        System.out.println((end - start) / 1000.0 + '秒'); // 123,1,2,31186.005
    }
    // 字节流：一次读写一个字节
    public static void method1 () throws IOException {
        FileInputStream fis = new FileInputStream("D://wch//test.doc");
        FileOutputStream fos = new FileOutputStream("D://wch//test-copy1.doc");
        int b;
        while ((b = fis.read()) != -1){
            fos.write(b);
        }
        fos.close();
        fis.close();
    }
    // 字符字节：一次读取一个字节数组
    public static void method2 () throws IOException {
        FileInputStream fis = new FileInputStream("D://wch//test.doc");
        FileOutputStream fos = new FileOutputStream("D://wch//test-copy2.doc");
        int len;
        byte[] bytes = new byte[8192];
        while ((len = fis.read(bytes)) != -1){
            fos.write(bytes,0,len);
        }
        fos.close();
        fis.close();
    }
    // 字节缓冲流：一次读写一个字节
    public static void method3 () throws IOException {
        BufferedInputStream bis = new BufferedInputStream(new FileInputStream("D://wch//test.doc"));
        BufferedOutputStream bos = new BufferedOutputStream(new FileOutputStream("D://wch//test-copy3.doc"));
        int b;
        while ((b = bis.read()) != -1){
            bos.write(b);
        }
        bos.close();
        bis.close();
    }
    // 字节缓冲流：一次读取一个字节数组
    public static void method4 () throws IOException {
        BufferedInputStream bis = new BufferedInputStream(new FileInputStream("D://wch//test.doc"));
        BufferedOutputStream bos = new BufferedOutputStream(new FileOutputStream("D://wch//test-copy4.doc"));
        int len;
        byte[] bytes = new byte[8192];
        while ((len = bis.read(bytes)) != -1){
            bos.write(bytes,0,len);
        }
        bos.close();
        bis.close();
    }
}
