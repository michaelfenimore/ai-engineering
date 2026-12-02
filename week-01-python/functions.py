def calculate_cost(tokens: int, price: float) -> float:
    """
    Calculate the cost of tokens based on the price per million tokens.

    Args:
        tokens (int): The number of tokens.
        price (float): The price in dollars per 1,000,000 tokens.

    Returns:
        float: The total cost of the tokens.
    """
    return (tokens / 1_000_000) * price


input_cost = calculate_cost(2500, 3.00)
output_cost = calculate_cost(750, 15.00)

total_cost = input_cost + output_cost

print(f"Total API Costs: ${total_cost:.5f}")
