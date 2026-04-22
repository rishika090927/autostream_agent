from agent import Agent


def main():
    agent = Agent()

    print("\n AutoStream AI Agent Started")
    print("Type 'exit' to stop\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            print("Agent: Goodbye")
            break

        response = agent.run(user_input)
        print("Agent:", response)


if __name__ == "__main__":
    main()