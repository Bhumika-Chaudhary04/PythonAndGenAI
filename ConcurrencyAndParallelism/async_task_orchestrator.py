import asyncio


async def task_a():
    """Complete Task A first."""
    await asyncio.sleep(1)
    print("Task A completed.")


async def task_b():
    """Run Task B after Task A."""
    print("Task B started.")
    await asyncio.sleep(1)
    print("Task B completed.")


async def orchestrate_tasks():
    """Chain dependent async tasks."""
    await task_a()
    await task_b()


if __name__ == "__main__":
    asyncio.run(orchestrate_tasks())
