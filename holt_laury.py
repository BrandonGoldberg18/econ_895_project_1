def build_holt_laury():
    """Returns list of Holt-Laury lottery pairs (option A and option B) 
        following the original AER 2002 paper

        Each row corresponds to one choice pair with probabilities of high outcomes increasing from 0.1
        to 1.0 in steps of 0.1
    
        returns:
            holt_laury_lotteries, list of lists of dictionaries
                inner list is a pair of lotteries for choice
    
    """

    holt_laury_lotteries = []

    probs = [i/10 for i in range(1,11)] #defines probabilities at being between 0.1 and 1.0
    for p in probs:
        #option A
        lot_a = [{'prob': p, 'out': 2.0}, {'prob': 1-p, 'out': 1.6}]
    
        #option B
        lot_b = [{'prob':p, 'out': 3.85}, {'prob': 1-p, 'out': 0.10}]

        holt_laury_lotteries.append([lot_a, lot_b])

    return holt_laury_lotteries


def holt_laury_choices(lottery_list, u = None):
    """Returns list of lottery choices from lottery_list
    
        If u == None, human makes choices, otherwise
            lottery choice(inner_list, u) makes choices.
    
        args:
            lottery_list = [[lottery, ..., lottery], ..., 
                            [lottery, ..., lottery]]
            u, utility function over payoffs, or None
        returns:
            lottery_list_choices
    
    """
    lottery_list_choices = []

    for i, lotteries in enumerate(lottery_list, start=1):
        if u is None:

            #human input. Prints the options and asks for the user to choose between option A or B
            #by choosing either 0 or 1 respectively
            print(f"Row {i} lotteries:")
            for j, lot in enumerate(lotteries):
                print(f"  Option {['A','B'][j]}: {lot}")

            while True:
                try:
                    choice = int(input(f"Row{i}: Choose 0 for option A, or 1 for option B:"))
                    if choice in [0, 1]:
                        break
                    else:
                        print("Invalid input. Enter 0 or 1.")
                except ValueError:
                    print("Invalid input. Enter 0 or 1.")
        else:
            #agent chooses based on expected utility
            from lotteries import lottery_choice
            choice, _ = lottery_choice(lotteries, u)

        lottery_list_choices.append(choice)

    return lottery_list_choices
    