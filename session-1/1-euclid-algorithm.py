# =============================================================================
# Implement Euclid's algorithm to find GCD(15265, 15) and
# Calculate the number of times mod and assignment operations will be required.
# =============================================================================

# =============================================================================
# Step-by-Step Euclidean Algorithm
# Step 1: 15265 = 1017 * 15 + 10 [mod(15265, 15) = 10]
# Step 2: 15 = 1 * 10 + 5 [mod(15, 10) = 5]
# Step 3: 10 = 2 * 5 + 0 [mod(10, 5) = 0]
#
# Since the remainder is now 0, the last non-zero remainder is the GCD.
# GCD(15265, 15) = 5
#===============================================================================

def gcd_euclid_operation_count(a: int, b: int) -> list[int]:
    """Calculate modulo & assignment operation count
    Args:
        a: The larger number in comparison of second number
        b: The smaller number in comparison of a

    Returns:
        [mod_operation_count, assignment_operation_count]
    """

    mod_ops: int = 0
    assign_ops: int = 0

    while b != 0:
        # Standard Euclidean step: a, b = b, a % b
        a, b = b, a % b
        mod_ops += 1      # 1 modulo per iteration
        assign_ops += 2   # 2 assignments per iteration (updating a and b)

    return [mod_ops, assign_ops]

def main():
    [mod_operation_count, assignment_operation_count] = gcd_euclid_operation_count(15265, 15)
    print(f"Modulo operations: {mod_operation_count}")
    print(f"Assignment operations: {assignment_operation_count}")

if __name__ == "__main__":
    main()
