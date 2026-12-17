\# tool-mqtt-pubsub



一个用 Python 写的 MQTT 收发小工具：一个终端订阅话题收消息，另一个终端往同一个话题发消息。



\## 怎么装



需要 Python 3 和 paho-mqtt 库（2.x 版本）：



pip install paho-mqtt



\## 怎么跑



开两个终端，都先进入这个文件夹。



终端 1 —— 先启动接收端，它会一直挂着等消息：



python sub.py --topic lxlmf/test2026/abc



屏幕会显示：



连接成功

已订阅lxlmf/test2026/abc



终端 2 —— 再启动发送端，发一条消息：



python pub.py --topic lxlmf/test2026/abc --message "hello mqtt"



屏幕会显示：



已发送:hello mqtt

话题:lxlmf/test2026/abc



\## 输出示例



回到终端 1，会立刻多出一行：



\[lxlmf/test2026/abc]hello mqtt



看到这一行就说明收发通了。停止接收端按 Ctrl+C。



\## 两个关键点



\- 两边的 --topic 必须一模一样，否则收不到。

\- broker.emqx.io 是公共测试服务器，全网共用，话题起特别一点，避免收到别人的消息。



