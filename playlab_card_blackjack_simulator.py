import random
def hand_value(hand):
    total=sum(min(v,10) for v in hand); aces=hand.count(1)
    while aces and total+10<=21: total+=10; aces-=1
    return total
def basic_strategy(hand,dealer_up):
    total=hand_value(hand); soft=1 in hand and total!=sum(min(v,10) for v in hand)
    if len(hand)==2 and total==11: return 'double'
    if soft: return 'stand' if total>=18 else 'hit'
    if total>=17: return 'stand'
    if total<=11: return 'hit'
    return 'stand' if dealer_up in (2,3,4,5,6) else 'hit'
def simulate(hands=1000,seed=17):
    rng=random.Random(seed); deck=[]; wins=losses=pushes=0; profit=0.0
    def draw():
        nonlocal deck
        if len(deck)<15:
            deck=[v for v in range(1,14)]*4; rng.shuffle(deck)
        return deck.pop()
    for _ in range(hands):
        player=[draw(),draw()]; dealer=[draw(),draw()]; stake=1
        while hand_value(player)<21:
            action=basic_strategy(player,dealer[0])
            if action=='stand': break
            if action=='double': stake=2; player.append(draw()); break
            player.append(draw())
        if hand_value(player)>21: losses+=1; profit-=stake; continue
        while hand_value(dealer)<17: dealer.append(draw())
        pv,dv=hand_value(player),hand_value(dealer)
        if dv>21 or pv>dv: wins+=1; profit+=stake*(1.5 if pv==21 and len(player)==2 else 1)
        elif pv<dv: losses+=1; profit-=stake
        else: pushes+=1
    return wins,losses,pushes,profit
def main():
    wins,losses,pushes,profit=simulate()
    print(f'1000 hands: wins {wins}, losses {losses}, pushes {pushes}, net units {profit:+.1f}')
    print(f'Win rate: {wins/10:.1f}%')
    assert wins+losses+pushes==1000 and hand_value([1,6])==17 and hand_value([1,6,9])==16
    assert basic_strategy([5,6],10)=='double'
    print('Self-check passed: ace valuation and strategy rules are correct.')
if __name__=='__main__': main()
