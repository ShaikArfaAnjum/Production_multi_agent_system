
class Calculator:
    """A safe calculator tool that evaluates simple math expressions."""

    def run(self, task: str):
        try:
            # Extract the mathematical expression
            expr = task.lower().replace("calculate", "").strip()

            # Safety check
            allowed = "0123456789+-*/(). "
            if not all(c in allowed for c in expr):
                return "Invalid characters in expression."

            result = eval(expr)
            return f"Result: {result}"

        except Exception as e:
            return f"Calculator error: {e}"
