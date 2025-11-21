def todo_list_program():
    tasks = []

    print("=== โปรแกรม To-Do List ===")
    print("คำสั่งที่ใช้ได้: add <งาน>, list, remove <หมายเลข>, exit")

    while True:
        command = input("> ").strip()

        if command.startswith("add "):
            task = command[4:].strip()
            if task:
                tasks.append(task)
                print(f"เพิ่มงานแล้ว: {task}")
            else:
                print("กรุณาระบุชื่องานหลังคำสั่ง add")

        elif command == "list":
            if tasks:
                print("=== รายการที่ต้องทำ ===")
                for i, task in enumerate(tasks, start=1):
                    print(f"{i}. {task}")
            else:
                print("ไม่มีงานในลิสต์")

        elif command.startswith("remove "):
            try:
                index = int(command[7:].strip()) - 1
                if 0 <= index < len(tasks):
                    removed_task = tasks.pop(index)
                    print(f"ลบงานแล้ว: {removed_task}")
                else:
                    print("ไม่พบหมายเลขงานในลิสต์")
            except ValueError:
                print("กรุณาระบุหมายเลขงานที่ถูกต้อง")

        elif command == "exit":
            print("ออกจากโปรแกรมเรียบร้อย")
            break

        else:
            print("ไม่รู้จักคำสั่งนี้ ลองใช้: add, list, remove, exit")


# เรียกใช้โปรแกรม
todo_list_program()
