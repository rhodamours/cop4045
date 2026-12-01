m = 2**32
a = 22695477
c = 1

# (a * x + c) % m

class RndSeq():
    
    def __init__(self, x0, n):
        '''x0: the seed
        n: amount of numbers to generate'''
        self.x0 = x0
        self.n = n
        
        self.x = x0
    
    def __next__(self):
        if self.n >= 0 and self.current >= self.n:
            raise StopIteration
            
        self.x = self.generate(self.x)
        self.current += 1
        return self.x
    
    def __iter__(self):
        self.current = 0
        return self
    
    def generate(self, x):
        return (a * x + c) % m

def rnd_gen(x0, n):
    x = x0
    i = 1
    
    yield (a * x + c) % m
    
    while True:
        if n >= 0 and i >= n:
            break
        x = (a * x + c) % m
        yield x
        i += 1
    

def main():
    gen_class = RndSeq(2, 10)
    it = iter(gen_class)
    print("List created with class: " + str(list(it)))
    
    gen = rnd_gen(2, 10)
    print("\nList created with generator: " + str(list(gen)))

if __name__ == '__main__':
    main()