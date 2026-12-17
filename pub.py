import argparse
#把工具箱命名为mqtt
import paho.mqtt.client as mqtt
#造一个参数解析器，description是说明文字
parser=argparse.ArgumentParser(description="MQTT消息发送端")
#规定必须传--topic，否则报错
parser.add_argument("--topic",required=True,help="要发送的话题")
#可选参数--message,不穿默认hello mqtt
parser.add_argument("--message",default="hello mqtt",help="要发送的内容")
#真正读取命令，结果放进 args。以后用 args.topic、args.message 取值
args=parser.parse_args()

#造一个 MQTT 客户端，指定新版回调格式。
client=mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
#连公共服务器：地址、端口 1883、心跳 60 秒。
client.connect("broker.emqx.io",1883,60)
#开后台网络循环。没这行消息发不出去。
client.loop_start()

#核心：往指定话题发消息。
result=client.publish(args.topic,args.message)
#等消息真正发完，防止程序退太快。
result.wait_for_publish()

print(f"已发送:{args.message}")
#打印发到哪个话题。
print(f"话题:{args.topic}")

#断开服务器。
client.disconnect()
#关掉后台循环。
client.loop_stop()