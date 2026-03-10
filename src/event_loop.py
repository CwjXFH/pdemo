import asyncio


async def print_hi(second: int, msg: str):
    print(f"ready say hi {msg}")
    await asyncio.sleep(second)
    print(f"hi {msg}")


# async def main():
#     t1 = asyncio.create_task(print_hi(2, "t1"))
#     t2 = asyncio.create_task(print_hi(1, "t2"))
#     await t1
#     await t2
#     print("main done")


async def main():
    await asyncio.gather(
        print_hi(2, "t1"),
        print_hi(1, "t2"),
    )
    print("main done")


asyncio.run(main())

# 下面代码演示asyncio.run()的基本原理
# event_loop = asyncio.new_event_loop()
#
# main_task = event_loop.create_task(main())
# main_task.add_done_callback(lambda t: print("main done"))
#
# event_loop.run_until_complete(main_task)
