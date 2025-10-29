
# linear utility function. Risk neutrality
def linear_utility(m, a=5, b=.75):
    """linear utility of money
    
        args: m, float, amount of money.
              a, float, intercept.
              b, float, slope.
              
        returns: util, float, utility of money m.    
    """
    util = a + b*m
    return util
linear_utility(5,a=0,b=1)

#square root utility function: risk averse

def sqrt_utility(m):
    """square root utility of money 

        args: m, float, amount of money

        returns: util, float, utility of money m.
    """
    util = m**0.5 
    return util

#quadratic utility. risk loving

def quadratic_utility(m):
    """quadratic utility of money
    
        args: m, float, amount of money
            
        returns: util, float, utility of money m.

        """
    util = m**2
    return util

#CARA (exponential) utility function (Constant Absolute Risk Aversion)

import math

def cara_utility(m, lam=0.001):
    """CARA utility function (exponential, constant absolute risk aversion)
        
        args: 
            m: float, amount of money
            lam: float, utility of money m

        returns:
            util: float, utility of money m
            
        notes:
            U(m) = -exp(lam*m)
            exhibits constant absolute risk aversion
            larger lam = more risk averse
    """
    util = -math.exp(-lam*m)
    return util

