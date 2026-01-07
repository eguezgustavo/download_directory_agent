from agent import agent


def _chat():
    while True:
        user_input = input("> ")
        if user_input.lower() in ("\\quit", "\\exit"):
            print("Goodbye!")
            break

        print("...", end="", flush=True)

        result = agent.invoke(user_input)

        print("\r" + " " * 80, end="\r")
        print(result.content)


if __name__ == "__main__":
    _chat()
