
import ast
import operator
import json
from datetime import datetime


# --------------------------------
# Tool 1: Safe Calculator
# --------------------------------

OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow
}

UNARY_OPERATORS = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg
}


def calculate(expression):
    """Safely evaluate a basic mathematical expression."""

    if not isinstance(expression, str) or len(expression) > 100:
        return "Invalid or too-long expression."

    try:
        tree = ast.parse(expression, mode="eval")

        def evaluate(node):

            if isinstance(node, ast.Expression):
                return evaluate(node.body)

            elif isinstance(node, ast.Constant):
                if type(node.value) not in (int, float):
                    raise ValueError("Only numbers are allowed.")
                return node.value

            elif isinstance(node, ast.BinOp):
                op_type = type(node.op)

                if op_type not in OPERATORS:
                    raise ValueError("Unsupported operation.")

                left = evaluate(node.left)
                right = evaluate(node.right)

                if op_type == ast.Pow and abs(right) > 10:
                    raise ValueError("Exponent is too large.")

                result = OPERATORS[op_type](left, right)

                if abs(result) > 10**15:
                    raise ValueError("Result is too large.")

                return result

            elif isinstance(node, ast.UnaryOp):
                op_type = type(node.op)

                if op_type not in UNARY_OPERATORS:
                    raise ValueError("Unsupported operation.")

                return UNARY_OPERATORS[op_type](
                    evaluate(node.operand)
                )

            else:
                raise ValueError("Invalid mathematical expression.")

        return evaluate(tree)

    except Exception as error:
        return f"Calculator error: {error}"


# --------------------------------
# Tool 2: Product Lookup
# --------------------------------

def lookup_product(product_id):
    """Search for a product using its ID."""

    try:
        with open("data.json", "r", encoding="utf-8") as file:
            products = json.load(file)

        product = products.get(product_id.upper())

        if product:
            return json.dumps(product, ensure_ascii=False)

        return f"Product {product_id} was not found."

    except Exception as error:
        return f"Lookup error: {error}"


# --------------------------------
# Tool 3: Current Date and Time
# --------------------------------

def get_current_datetime():
    """Return the current local date and time."""

    return datetime.now().astimezone().strftime(
        "%Y-%m-%d %H:%M:%S %Z"
    )


# --------------------------------
# Tool Definitions
# --------------------------------

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "calculate",
            "description": "Calculate a mathematical expression.",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {
                        "type": "string",
                        "description": "The mathematical expression, e.g. 25 * 40"
                    }
                },
                "required": ["expression"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "lookup_product",
            "description": "Find product information using its product ID.",
            "parameters": {
                "type": "object",
                "properties": {
                    "product_id": {
                        "type": "string",
                        "description": "The product ID, e.g. P101"
                    }
                },
                "required": ["product_id"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_current_datetime",
            "description": "Get the current local date and time.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    }
]


# Map tool names to Python functions
AVAILABLE_FUNCTIONS = {
    "calculate": calculate,
    "lookup_product": lookup_product,
    "get_current_datetime": get_current_datetime
}
