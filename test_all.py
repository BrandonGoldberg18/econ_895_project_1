# test_all.py
# -----------------------------
# This script runs tests for all functions in the project
# -----------------------------

from utilities import sqrt_utility
from lotteries import expected_utility, reduce_lottery, certainty_equivalent, risk_premium, lottery_choice
from holt_laury import build_holt_laury, holt_laury_choices
from stepwise_elicitation import stepwise_e

def main():
    print("==== Testing Expected Utility, CE, Risk Premium ====")
    simple_lottery = [{'prob': 0.4, 'out': 5}, {'prob': 0.6, 'out': 50}]
    print("Simple Lottery:", simple_lottery)

    eu = expected_utility(simple_lottery, sqrt_utility)
    ce = certainty_equivalent(simple_lottery, sqrt_utility)
    rp = risk_premium(simple_lottery, sqrt_utility)
    print(f"Expected Utility: {eu:.3f}")
    print(f"Certainty Equivalent: {ce:.3f}")
    print(f"Risk Premium: {rp:.3f}")

    print("\n==== Testing Lottery Choice ====")
    lotteries_list = [
        [{'prob': 0.5, 'out': 10}, {'prob': 0.5, 'out': 20}],
        [{'prob': 0.2, 'out': 5}, {'prob': 0.8, 'out': 25}],
        [{'prob': 0.7, 'out': 15}, {'prob': 0.3, 'out': 30}]
    ]
    idx, eu_best = lottery_choice(lotteries_list, sqrt_utility)
    print(f"Best lottery index: {idx}, EU: {eu_best:.3f}")

    print("\n==== Testing Holt-Laury Procedure ====")
    holt_lottery_pairs = build_holt_laury()
    print(f"Number of Holt-Laury pairs: {len(holt_lottery_pairs)}")
    hl_choices = holt_laury_choices(holt_lottery_pairs, sqrt_utility)
    print("Simulated Holt-Laury choices (0=A,1=B):")
    print(hl_choices)

    print("\n==== Testing Stepwise Elicitation ====")
    known_pts, V = stepwise_e(u=sqrt_utility, max_pay=100, n_steps=4)
    print("Known points from stepwise elicitation:")
    for p, u_val in sorted(known_pts):
        print(f"Payoff: {p:.2f}, Utility: {u_val:.2f}")
    test_vals = [0, 25, 50, 75, 100]
    print("Piecewise linear utility function values:")
    for val in test_vals:
        print(f"V({val}) = {V(val):.2f}")

if __name__ == "__main__":
    main()
