filer = open('text.txt', 'r')

# from collections import Counter
# d = dict(Counter(filer.read().split()))

dd = {}
for s in filer.read().split():
    dd[s] = dd.get(s, 0) + 1

print(dd, sep='\n')

def my_get(d: dict, k, default=None):
    try:
        return d[k]
    except KeyError:
        return default
