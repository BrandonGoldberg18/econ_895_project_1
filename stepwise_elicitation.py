def stepwise_e(u=None, max_pay=100, n_steps=4):
    """
    Stepwise elicitation of a piecewise linear utility function.

    This function implements the stepwise elicitation algorithm to build a piecewise linear 
    approximation of a human subject's utility function.

    Algorithm:
        1. Initialize U(min) = 0 and U(Max)= 100.
        2. Iteratively elicit certainty equivalents (CEs) for 50/50 lotteries
            formed from two known points. Compute utility of CE using expected
            utility of the lottery 
        3. Repeat until n_steps CE points are elicited. 
        4. Build a piecewise linear utility function connecting all known points

    Args:
        u (function, optional): True utility function for simulation. If none, 
            Human input will be requested for each CE
        max_pay, float, maximum payoff to normalize utility
        n_steps, int, number of additional points to elicit beyond min and max

    Returns:
        known_points, lists of tuples, sorted list of (payoff, utility) pairs
        piecewise_linear, function, piecewise linear utility function
    """

    #create a 50/50 lottery
    def make_5050_lottery(pay1, pay2):
        """creates a 50/50 lottery between two payoffs.
        
            args:
                pay1, float, first payoff
                pay2, float, second payoff
                
            returns:
                lottery, list of dictionaries, list of outcomes with probability and payoff
        """
        return [{'prob': 0.5, 'out': pay1}, {'prob': 0.5, 'out': pay2}]
    
    #step 1: initialize known points
    known_points = [(0,0), (max_pay, 100)] #(payoff,utility)

    #step 2: iteratively elicit CE points
    for step in range(n_steps):
        #pick two known points to form lottery: simplest choice is min/max first,
        #then always pick adjacent points to refine linear function
        known_points.sort(key=lambda t: t[0])
        x, Ux = known_points[step % (len(known_points)-1)] #left endpoint
        y, Uy = known_points[step % (len(known_points)-1) + 1] #right endpoint

        lottery = make_5050_lottery(x, y)

        if u is None:
            #ask for human certainty equivalent
            while True:
                try:
                    ce = float(input(f"Step {step+1}: Enter certainty equivalent of lottery [{x},0.5,{y},0.5]: "))
                    if x <= ce <= y:
                        break
                    else:
                        print(f"CE must be between {x} and {y}.")
                except ValueError:
                    print("Invalid input. Enter a numeric value.")

        else:
            #simulate CE using known utility function
            from lotteries import certainty_equivalent
            ce = certainty_equivalent(lottery, u)

        #compute utility of CE as expected utility of the lottery
        U_ce = 0.5*Ux + 0.5*Uy

        #add new point
        known_points.append((ce, U_ce))

    #step 3: construct piecewise linear function
    def piecewise_linear(m):
        """ Returns the utility of a payoff m using linear interpolation
        between known points
        
        Args:
            m, float, monetary payoff
            
        Returns:
            float, utility of m according to piecewise linear function
        
        """

        known_points_sorted = sorted(known_points, key=lambda t: t[0])
        for i in range(len(known_points_sorted)-1):
            x, Ux = known_points_sorted[i]
            y, Uy = known_points_sorted[i+1]
            if x <= m <= y:
                return Ux + (Uy-Ux)*(m-x)/(y-x)
        #if m is outside the known range, extrapolate linearly
        if m < known_points_sorted[0][0]:
            x, Ux = known_points_sorted[0]
            y, Uy = known_points_sorted[1]
            return Ux + (Uy-Ux)*(m-x)/(y-x)
        if m > known_points_sorted[-1][0]:
            x, Ux = known_points_sorted[-2]
            y, Uy = known_points_sorted[-1]
            return Ux + (Uy-Ux)*(m-x)/(y-x)

    
    return known_points, piecewise_linear