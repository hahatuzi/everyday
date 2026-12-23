## 掌柜智库
[!视频地址]https://www.bilibili.com/video/BV1GjMw6UEZ4/?spm_id_from=333.788.player.switch&vd_source=38bfdc0422e130e7437cc395020dbdd6&p=19
## 目录

## 一、项目概述
  ### 1.1 项目定位与目标
  ### 1.2 核心功能特性
  ### 1.3 适用场景
  ### 1.4 项目准备
  - (1)根据requirements.txt安装依赖
  - (2)安装milvus
  ```
    // requirements.txt
    # 添加额外的源
    --extra-index-url https://download.pytorch.org/whl/cul128

    # 正常写包名，pip会自动取上面的extra-index里匹配合适的版本
    torch
    torchvision

    # 剩下的包会优先匹配你本地配置的默认清华源
    minio
    langchain-openai
    langgraph
    grandalf
    pymilvus[milvus_lite]
    pymilvus[model]
    sentence-transfromers
    neo4j
    pymongo
    mineru[all]
    openai-agents
  ```
  ```py
    cd .\knowledge\
    .\.venv\Scripts\activate.ps1
    python -m pip install -r .\requirements.txt // 在激活虚拟环境后，不要直接运行 pip，而是通过当前环境的 Python 解释器调用 pip 模块
  ```
  ```
  ====================docker-compose.yml====================
  version: '3.5'
  services:
    etcd: # 容器的名字(集合的元数据)
      container_name:milvus-etcd #固定容器名称，方便后期通过 docker 命令直接管理
      image:quay.io/coreos/etcd:v3.5.25 # 指定使用的 etcd 官方镜像及具体版本号 v3.5.25
      environment:#配置容器运行时的核心环境变量
        - ETCD_AUTO_COMPACTION_MODE=revision #开启自动压缩，模式为基于版本号 (revision) 压缩
        - ETCD_AUTO_COMPACTION_RETENTION=1000 #保留最近的1000 个版本，更早的历史变更将被清理，防止内存撑爆
        - ETCD_QUOTA_BACKEND_BYTES=4294967296 #设置数据库后端存储配额上限为 4GB (4294967296 字节)
        - ETCD_SNAPSHOT_COUNT=50000 #每当发生50000次事务变更时，触发一次持久化快照打盘
      volumes:#配置目录映射，实现数据持久化(即便容器被删，数据依然在宿主机上)
        - ${DOCKER_VOLUME_DIRECTORY:-.}/volumes/etcd:/etcd # 将宿主机目录挂载到容器内的 /etcd 目录
      command: etcd -advertise-client-urls=nttp://etcd:2379 -1isten-client-urls http://0.0.0.0:2379 --data-dir /etcd 覆默认后动命，设监
      healthcheck:# 容器健康检查机制，决定了依赖它的服务何时能启动
        test:["CMD","etcdctl"，"endpoint"，"health"]#使用etcd 自带的命令行工具测试端点存活状态
        interval:30s #检查频率:每 30秒执行一次
        timeout:20s#超时时间:每次检查最多等待 20秒
        retries:3 #容错次数:连续失败3 次则将容器状态标记为 unhealthy
      restart: always #重后策略:无论容器因何种原因退出(如宿主机重后)，Docker都会自动将其拉起
    minio:#容器的名字(索引文件以及向量数据)
      container_name: milvus-minio
      image: minio/minio:RELEASE.2024-12-18T13-15-44Z
      environment:
        MINIO_ACCESS_KEY: minioadmin
        MINIO_SECRET_KEY: minioadmin
      ports:
        - "9001:9001"
        - "9000:9000
      volumes:
        - ${DOCKER_ VOLUME_DIRECTORY:-.}/volumes/minio:/minio_data
      command: minio server /minio_data --console-address ":9001"
      healthcheck:
        test: ["CMD", "curl", "-f", "http://localhost:9000/minio/health/live"]
        interval: 30s
        timeout: 20s
        retries: 3
    standalone: # milvus
      container name: milvus-standalohe
      image: milvusdb/milvus:v2.6.11
      command: ["milvus", "run", "standalone"]
      security_opt
      - seccomp:unconfined
      environment:
        ETCD_ENDPOINTS: etcd:2379
        MINIO_ADDRESS: minio:9000
        MQ_TYPE: woodpecker
      volumes:
        - ${DOCKER_VOLUME_DIRECTORY:-.}/volumes/milvus:/var/lib/milvus
      healthcheck:
        test: ["CMD", "curl", "-f", "http://localhost:9091/healthz"]
        interval: 30s
        start_period: 90s
        timeout: 20s
        retries: 3
      ports:
        - "19530:19530"
        - "9091:9091"
      depends_on:
        - "etcd"
        - "minio"
  networks:
    default:
      name: milvus
  docker run --name-mongodb -p 2017:2017
  ```
## 二、系统架构
  ### 2.1 整体架构图
  ### 2.2 核心模块说明
  ### 2.3 数据流向图
  - (1)导入流程数据流
  - (2)查询流程数据流
  ### 2.4 技术栈选型
## 三、核心技术原理
## 四、项目目录说明
## 五、数据处理流程
  ### 5.1 文档导入流程
  ### 5.2 知识抽取过程
## 六、前后端数据交互
## 七、快速开始
## 八、附录
  ### 8.1 Milvus集合Schema
  - 文档切片
  - 图谱实体