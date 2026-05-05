def browser_history_navigation():
    """Simulate browser back and forward navigation using stacks."""
    back_stack = []
    forward_stack = []
    current_page = None

    def visit(page):
        nonlocal current_page
        if current_page is not None:
            back_stack.append(current_page)
        current_page = page
        forward_stack.clear()

    def back():
        nonlocal current_page
        if back_stack:
            forward_stack.append(current_page)
            current_page = back_stack.pop()

    def forward():
        nonlocal current_page
        if forward_stack:
            back_stack.append(current_page)
            current_page = forward_stack.pop()

    visit("A")
    visit("B")
    visit("C")
    back()

    return f"Current Page: {current_page}"


if __name__ == "__main__":
    print(browser_history_navigation())
