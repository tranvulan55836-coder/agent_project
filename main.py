from tools import extract_order_info
from memory import Memory

memory = Memory()

print("Agent 已启动（输入 quit 退出）")

while True:

    user_input = input("\n用户：")

    if user_input.lower() == "quit":
        break

    memory.add("user", user_input)

    print("\n[Thought]")
    print("我需要提取订单信息")

    print("\n[Action]")
    print("调用 extract_order_info tool")

    result = extract_order_info(user_input)

    print("\n[Observation]")
    print(result)

    memory.add("assistant", str(result))
    memory.add("assistant", "我已提取订单信息")