import argparse
#把工具箱命名为mqtt方便调用
import paho.mqtt.client as mqtt
#造一个能读参数的解析器
parser=argparse.ArgumentParser(description="MQTT消息接收端")
#规定必须传入参数--topic,help是说明文字
parser.add_argument("--topic",required=True,help="要订阅的话题")
#读取命令行，把结果放进args，以后用args.topic取话题
args=parser.parse_args()
#定义一个函数：连上服务器后自动执行。括号里那些是库自动给你的东西。
def on_connect(client,userdata,flags,reason_code,properties):
    #reason_code 是连接结果。0 代表连接成功。
    if reason_code==0:
        print("连接成功")
        #核心动作：订阅命令行传进来的话题。
        client.subscribe(args.topic)
        #打印订阅了什么。
        print(f"已订阅{args.topic}")
    else:
        #把失败原因码打出来，方便排查
        print(f"连接失败：{reason_code}")

#定义函数：每收到一条消息自动执行。
def on_message(client,userdata,msg):
    #payload 是字节，转成文字。变量名 test 能跑，改成 text 更好懂
    test=msg.payload.decode("utf-8",errors="replace")
    #打印话题和内容。少个空格，不影响。
    print(f"[{msg.topic}]{test}")

#造 MQTT 客户端。
client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
#登记：连上后调用 on_connect。
client.on_connect=on_connect
#登记：收到消息后调用 on_message。
client.on_message=on_message
#连接服务器
client.connect("broker.emqx.io",1883,60)
#一直挂着收消息，Ctrl+C 才停。
client.loop_forever()