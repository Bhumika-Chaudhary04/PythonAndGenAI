def invoke(command_name, commands_dict):
    if command_name not in commands_dict:
        return f"Command '{command_name}' not found"

    return commands_dict[command_name]()

print(invoke("start", {"start": lambda: "System started"}))
