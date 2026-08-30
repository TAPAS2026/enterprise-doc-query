# rag_pipeline/agent.py

class Agent:
    def __init__(self, rag_pipeline):
        self.rag_pipeline = rag_pipeline

    def run(self, query: str) -> str:
        """
        Executes the agent workflow:
        1. Plan the task
        2. Retrieve relevant context
        3. Reason over the context
        4. Validate and return the final answer
        """
        print("Agent planning task...")

        # Step 2: Retrieve + Reason
        response = self.rag_pipeline.run(query)

        # Step 3: Validate
        if not response or "not initialized" in response:
            return "⚠️ Error: No documents loaded into the pipeline."

        return f"✅ Validated Response:\n{response}"
