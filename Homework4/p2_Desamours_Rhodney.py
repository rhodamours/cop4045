import p1_Desamours_Rhodney as p1
from itertools import islice, filterfalse
from functools import reduce

def gen_rndtup(m):
    num_gen = p1.rnd_gen(1, -1)
    
    while True:
        a = m
        b = m
        
        b = next(num_gen) % m
        b = b % m
        
        while a > b:
            a = next(num_gen) % m
            
        yield (a, b)
        
def main():
    # a
    tupping = gen_rndtup(28)
    
    
    print('a) First three elements of gen_rndtup(23):',
          next(tupping), next(tupping), next(tupping))
    
    # b
    tup_gen = gen_rndtup(10)
    
    bups = list(islice(filterfalse(lambda a: a[0] + a[1] < 6, tup_gen), 8))
    print('b)', bups)
    
    # c
    # less than 100
    a_gen = p1.rnd_gen(1, -1)
    b_gen = p1.rnd_gen(2, -1)
    
    c_gen = ((a % 100, b % 100) for a, b in zip(a_gen, b_gen) if a % 100 <= b % 100)
    c_list = list(islice(c_gen, 8))
    
    print('c)', c_list)
    
    # d
    geep = map(lambda x: x % 100, a_gen)
    brep = list(islice(filterfalse(lambda a: a % 13 != 0, geep), 10))
    
    print('d)', brep)
    
    # e
    hrup = list(islice(filterfalse(lambda a: a[0] + a[1] < 5, tup_gen), 10))
    grup = list(map(lambda a: a[0], hrup))
    frup = list(map(lambda a: a[1], hrup))
    
    res1 = reduce(lambda a, b: a + b, grup)
    res2 = reduce(lambda a, b: a + b, frup)
    
    res = (res1, res2)
    print('e)', res)
    
if __name__ == '__main__':
    main()