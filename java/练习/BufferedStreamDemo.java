package a03object;

import java.io.*;

public class BufferedStreamDemo {
    public static void main(String[] args) throws IOException {
        BufferedInputStream bis = new BufferedInputStream(new FileInputStream("D://wch//新建 DOC 文档.doc"));
        BufferedOutputStream bos = new BufferedOutputStream(new FileOutputStream("D://wch//新建 DOC 文档COPY2.doc"));
        // 一次读一个字节
        // int b;
        // while((b = bis.read())!= -1){
        //     bos.write(b);
        // }
        // 一次读多个字节
        byte[] bytes = new byte[1024];
        int len;
        while ((len = bis.read(bytes)) != -1) {
          bos.write(bytes, 0, len);
        }
        bos.close();
        bis.close();
    }
}
