from decimal import Decimal


def calculate_cost(tokens: int, price: Decimal) -> Decimal:
    """
    Calculate the cost of tokens based on the price per million tokens.

    Args:
        tokens (int): The number of tokens.
        price (Decimal): The price in dollars per 1,000,000 tokens.

    Returns:
        Decimal: The total cost of the tokens.
    """
    return (Decimal(tokens) / 1_000_000) * price


input_cost = calculate_cost(2500, Decimal("3.00"))
output_cost = calculate_cost(750, Decimal("15.00"))

total_cost = input_cost + output_cost

print(f"Total API Costs: ${total_cost:.5f}")
