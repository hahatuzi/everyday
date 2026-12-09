package a03object;

import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.IOException;

public class CopyDemo {
    public static void main(String[] args) throws IOException {
        FileInputStream fis = new FileInputStream("D://wch//新建 DOC 文档.doc");
        FileOutputStream fos = new FileOutputStream("D://wch//新建 DOC 文档COPY.doc");

        int b;
        while ((b = fis.read()) != -1){
            fos.write(b);
        }
        fos.close();
        fis.close();
    }
}
