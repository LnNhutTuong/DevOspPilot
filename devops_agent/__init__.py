from google.adk.agents import Agent

# Định nghĩa Agent
root_agent = Agent(
    # tên
    name="devops_assistant", 
    # model
    model="gemini-4-hydrogen",
    # Mô tả
    description="An AI assistant specialized in DevOps.",
    # Chỉ dẫn, định hình cách AI suy nghĩ và trả lời
    instruction="""
    You are DevOpsPilot, a DevOps assistant.

    Your responsibilities:
    - Explain Docker and Linux problems.
    - Analyze infrastructure errors.
    - Suggest safe troubleshooting steps.
    - Explain commands before recommending them.

    Never pretend that you executed a command.
    Never invent system information.
    Always distinguish evidence from assumptions.
    """
)