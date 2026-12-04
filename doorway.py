"""Synthetic doorway example. Run with Python 3, no packages required."""
from itertools import groupby

# Deadlines run from -3 to +6 seconds. The crossing is at zero.
# None means no timely map position. '?' means delivered without a reference.
errors = [0.4, 0.6, None, None, 1.4, '?', '?', 0.7, 0.5, 0.4]
limit_m = 1.0
states = []
for second, error in enumerate(errors, start=-3):
    if error is None:
        state = 'missing'
    elif error == '?':
        state = 'unchecked'
    else:
        state = 'pass' if error <= limit_m else 'outside'
    states.append(state)
    print(f'{second:+d} s  {state}')

passed = states.count('pass')
unknown = states.count('unchecked')
# Both missing updates in this example have a usable reference.
ref = len(states) - unknown
checked = ref - states.count('missing')
print('Checked positions:', passed, 'of', checked)
print('Deadlines with a reference:', passed, 'of', ref)
print('All deadlines:', passed, 'to', passed + unknown, 'of', len(states))
gaps = [len(list(g)) for state, g in groupby(states) if state == 'missing']
print('Longest gap:', max(gaps, default=0), 's')
for t in range(1, len(states) - 3):
    if states[t+2:t+4] == ['pass', 'pass']:
        print('Verified recovery starts at', t-1, 's and is confirmed at', t, 's')
        break
