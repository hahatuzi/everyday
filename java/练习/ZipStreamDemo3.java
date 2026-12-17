package a04generator;

import java.io.*;
import java.util.zip.ZipEntry;
import java.util.zip.ZipInputStream;
import java.util.zip.ZipOutputStream;

public class ZipStreamDemo1 {
    public static void main(String[] args) throws IOException {
        // 创建File对象表示压缩包的位置
        File src = new File("D://wch//");
        File destParent = src.getParentFile();
        File dest = new File(destParent, src.getName() + ".zip");

        ZipOutputStream zos = new ZipOutputStream(new FileOutputStream(dest));
        toZip(src, zos, src.getName());
        zos.close();
    }
    /*
    * 作用：获取src里面的每一个文件，编程ZipEntry对象，放入到压缩包中
    * src:数据源
    * zos:压缩流
    * name:压缩包内部的路径
     */
    public static void toZip(File src, ZipOutputStream zos,String name) {
        // 遍历src文件夹
        File[] files = src.listFiles();
        for (File file:files) {
          if(file.isFile()){
            // 创建ZipEntry对象，表示压缩包里面的每一个文件
            ZipEntry entry = new ZipEntry(name + "\\" + file.getName());
            zos.putNextEntry(entry);
            FileInputStream fis = new FileInputStream(src);
            int b;
            while((b = fis.read()) != -1){
                zos.write(b);
            }
            zos.closeEntry();
            zos.close();
           } else {
             toZip(file, zos, name + "\\" + file.getName());
           }
        }
    }
}
