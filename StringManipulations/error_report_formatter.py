def format_error_report(log_text):
    lines = log_text.split("\n")
    formatted_lines = []

    for line in lines:
        line = line.strip()

        if line.startswith("ERROR"):
            label = "Error"
            line = line.replace("ERROR at line", "")
        elif line.startswith("WARNING"):
            label = "Warning"
            line = line.replace("WARNING at line", "")
        else:
            formatted_lines.append(line)
            continue

        line_number, message = line.split(":", 1)
        formatted_lines.append(f"{label}: line {line_number.strip()} - {message.strip()}")

    return " ".join(formatted_lines)


if __name__ == "__main__":
    log = "ERROR at line12: missing ; \nWARNING at line15: unused variable"
    print(format_error_report(log))
