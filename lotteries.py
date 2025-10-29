def input_lottery():
    """builds a lottery from user input
        
        returns: 
            lottery: a list of dictionaries
                each dicitonary contains 'prob' (probability) and 'out' (outcome)
    """
    lottery = []
    n = int(input("how many outcomes does the lottery have? "))

    for i in range(n):
        print(f"\nOutcome {i+1}:")
        out = float(input(" Enter the outcome amount (out): "))
        prob = float(input(" Enter the probability of this outcome (prob): "))
        lottery.append({'prob': prob, 'out':out})

    total_p = sum(item['prob'] for item in lottery)
    if abs(total_p -1) > 1e-6:
        print(f"\n Warning: probabilities sum to {total_p}, not 1.")

    return lottery



import random
import math as np

def make_random_lotteries(number=2, max_pay = 100, compound=False, negative=False):
    """Builds a random list of lotteries
    
        Lottery payoffs are random draws beteen min_pay and max_pay,
        Lottery probabilities are random uniform draws that sum to one.
    
        args:
            number: int > 0, number of lotteries in list.
            max_pay: int, maximum possible payout
            compound: bool, if True allows compound lotteries one deep,
            negative: bool, if False min_pay = 0, if True min_pay = -max_pay.
        
        returns: 
            lotteries: a list of lotteries, each lottery is a list of dictionaries
            each dict has 'prob' and 'out', where out may be a number or a compound lottery

    """

    lotteries = []

    min_pay = -max_pay if negative else 0

    for _ in range(number):
        #randomnly choose number of outcomes (2-5)
        n_outcomes = random.randint(2, 5)

        #generate random probabilities that sum to 1
        raw_probs = [random.random() for _ in range(n_outcomes)]
        total = sum(raw_probs)
        probs = [p / total for p in raw_probs]

        lottery = []
        for p in probs:
            #decide outcome value
            if compound and random.random() < 0.3: #30% chance this outcome is a lottery
                #create a simple nested lottery
                nested_n = random.randint(2,3)
                raw_nested_probs = [random.random() for _ in range(nested_n)]
                total_nested = sum(raw_nested_probs)
                nested_probs = [np / total_nested for np in raw_nested_probs]

                nested_lottery = []
                for np_i in nested_probs:
                    out_val = random.uniform(min_pay, max_pay)
                    nested_lottery.append({'prob':np_i, 'out': out_val})
                outcome = {'prob':p, 'out':nested_lottery}
            else:
                #regular numeric outcome
                outcome = {'prob':p, 'out': random.uniform(min_pay, max_pay)}

            lottery.append(outcome)
        
        lotteries.append(lottery)

    return lotteries


#make_random_lotteries(2, 100, True, True)


def expected_value(lottery):
    """Calculate expected value of a lottery
    
        arg:
            lottery, list of dictioaries
        
        returns:
            ev, float, expected value of the lottery
    """
    
    ev = 0

    for result in lottery:
        if isinstance(result['out'], list):
            nested_result_ev = 0
            nested_ev = 0
            for nested_result in result['out']:
                nested_result_ev = nested_result['out'] * nested_result['prob']
                nested_ev += nested_result_ev
            result['out'] = nested_ev 
    
    for result in lottery:
        result_ev = result['out'] * result['prob']
        ev += result_ev
    
    return(ev)



def expected_utility(lottery, u):
    """Calculate expected utility of a lottery
    
        arg:
            lottery, list of dictionaries containing
                keys, values {'prob': prob, 'out': out}
                    prob, float between 0.0 and 1.0 inclusive
                    out, either another lottery or a float payoff
                    
            u, utility function, returns utility of a payoff outcome
        
        returns:
            eu, float, expected utility of the lottery
    """

    eu = 0.0

    for result in lottery:
        prob = result['prob']
        out = result['out']

        #if the outcome is anothery lottery (compound), recurse:
        if isinstance(out, list):
            out_utility = expected_utility(out, u)
        else:
            out_utility = u(out)

        eu += prob * out_utility

    return eu

def reduce_lottery(lottery):
    """ Reduces compound lottery to a simple lottery.
    
        A compound lottery has sub-lotteries as outcomes.
        A simple lottery only has payoffs as outcomes.
        
        args:
            lottery, list of dictionaries.
        returns:
            simple_lottery, list of dictionaries with no sub-lottery.
    """
    simple_lottery = []

    for result in lottery:
        prob = result['prob']
        out = result['out']

        #if the outcome is a lottery, expand it

        if isinstance(out, list):
            for subresult in out:
                new_prob = prob * subresult['prob']
                new_out = subresult['out']

                simple_lottery.append({'prob': new_prob, 'out': new_out})
            
        else:
            #if not compound, add directly
            simple_lottery.append({'prob': prob, 'out': out})

    return simple_lottery

def certainty_equivalent(lottery, u):
    """ Returns the certainty equivalent (ce) of a lottery.
    
        u(ce) = expected_utility(lottery, u)
        
        args:
            lottery, list of dictionaries.
            u, utility function defined over payoffs.
        returns:
            ce, float, certainty equivalent
    """
    #reduce the lottery to a simple lottery
    simple_lottery = reduce_lottery(lottery)


    eu = expected_utility(simple_lottery, u)  # Step 1: expected utility

    # Step 2: infer which utility function we’re using and invert accordingly
    name = u.__name__  # gets the name of the function, e.g. "u_sqrt" or "u_quadratic"

    if name == 'linear_utility':
        # u(x) = x
        ce = eu

    elif name == 'sqrt_utility':
        # u(x) = sqrt(x)  =>  inverse: x = (u)^2
        ce = eu ** 2

    elif name == 'quadratic_utility':
        # u(x) = x - 0.5*a*x^2, suppose a=0.001 for example
        a = 0.001
        # invert: u = x - 0.5*a*x^2 → 0.5*a*x^2 - x + u = 0 → quadratic formula
        ce = (1 - (1 - 2*a*eu)**0.5) / a

    elif name == 'cara_utility':
        # u(x) = -exp(-a*x)  =>  inverse: x = -ln(-u)/a
        a = 0.001
        ce = - (1/a) * np.log(-eu)

    else:
        raise ValueError("Unknown utility function. Please add inverse logic for this type.")
    
    return ce

def risk_premium(lottery, u):
    """ Returns the risk premium (rp) of a lottery.
    
        rp = expected_value(lottery) - certainty_equivalent(lottery, u)
        
        args:
            lottery, list of dictionaries.
            u, utility function defined over payoffs.
        returns:
            rp, float, risk premium
    """
    #step 1: reduce the lottery to a simple one
    simple_lottery = reduce_lottery(lottery)

    #step 2: expected monetary value of the lottery
    ev = expected_value(simple_lottery)

    #step 3: certainty equivalent of the lottery
    ce = certainty_equivalent(simple_lottery, u)

    #step 4: calculate risk premium
    rp = ev - ce

    return rp


def lottery_choice(lottery_list, u):
    """Calculate expected utility of a lottery
    
        arg:
            lottery_list, list of lotteries (each a list of dictionaries)
            u, utility function, returns utility of a payoff outcome
        
        returns:
            lottery_index, int, index of the lottery with the highest expected utility
            eu_lottery, float, expected utility of that lottery
    """
    lottery_index = 0

#compute expected utility of the first lottery as a starting point
    eu_lottery = expected_utility(reduce_lottery(lottery_list[0]), u)

#loop through the remaining lotteries
    for k, lottery in enumerate(lottery_list[1:], start=1):
        eu_test = expected_utility(reduce_lottery(lottery), u)
        if eu_test > eu_lottery:
            lottery_index = k
            eu_lottery = eu_test

    return lottery_index, eu_lottery
