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
    // 压缩单个文件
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
