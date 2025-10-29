# test_stepwise.py
from stepwise_elicitation import stepwise_e

# Example utility function
def sqrt_utility(m):
    """Square root utility function."""
    return m**0.5

def main():
    print("=== Testing Stepwise Elicitation ===")
    
    # Stepwise elicitation with 4 additional points, max payoff 100
    known_pts, V = stepwise_e(u=sqrt_utility, max_pay=100, n_steps=4)
    
    print("\nKnown points (payoff, utility):")
    for pt in sorted(known_pts):
        print(pt)
    
    # Test the piecewise linear function at some example payoffs
    test_payoffs = [0, 25, 50, 75, 100, 110]
    print("\nPiecewise linear utility estimates:")
    for m in test_payoffs:
        util = V(m)
        print(f"U({m}) = {util:.2f}")

if __name__ == "__main__":
    main()
