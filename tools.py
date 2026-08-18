def calculator(a, b):
    return float(a) + float(b)


if __name__ == "__main__":
    result = calculator(10, 20)
    print(result)

tools = [
    {
        "type": "function",
        "function": {
            "name": "calculator",
            "description": "Add two numbers together.",
            "parameters": {
                "type": "object",
                "properties": {
                    "a": {
                        "type": "number",
                        "description": "The first number."
                    },
                    "b": {
                        "type": "number",
                        "description": "The second number."
                    }
                },
                "required": ["a", "b"]
            }
        }
    }
]