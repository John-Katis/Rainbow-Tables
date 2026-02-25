from hashlib import sha1
from hashlib import blake2s
import random
from tqdm import tqdm

class Rainbow:
    def __init__(self, columns=5, pwdLength=0, rows=10):
        self.columns = columns
        self.rows = rows
        self.table = {}
        for i in tqdm(range(rows)):
            m = self.random_preimage(bit_length=26)
            h = self.make_chain(m)
            self.insert(h, m)


    def random_preimage(self, bit_length=26):
        '''Returns a byte array string with the given bit length'''
        x = random.randint (0,1<<bit_length)
        return str(x).encode("utf=8")

    def r(self, h, i, bitlength=26):
        '''i'th reduction function'''
        return (int(h, 16) + i) % (2**bitlength)

    def h(self, m):
        '''Produces hash digest in hex format for input message'''
        return sha1(str(m).encode("utf=8")).hexdigest()

    def make_chain(self, m):
        '''Creates chain starting with message m for all columns'''
        for i in range(self.columns):
            h = self.h(m)
            m = self.r(h, i, 26)
        return h

    def find(self, h):
        '''Returns a list of passwords yielding hash h'''
        if(h in self.table):
            return self.table[h]
        else: return []

    def insert(self, h, m):
        '''Insert hash message pairs'''
        self.table.setdefault(h, [])
        self.table[h].append(m)

    def search_preimage(self, start_hash):
        for col in range(self.columns, -1, -1):
            h = self.get_last_hash(start_hash, col)
            messages = self.find(h)
            for m in messages:
                reproduced_message = self.reproduce_message(m, start_hash)
                if reproduced_message != None:
                    return reproduced_message
        return ""

    def get_last_hash(self, start_hash, start_col):
        h = start_hash
        for col in range(start_col, self.columns-1):
            m = self.r(h, col)
            h = self.h(m)
        return h

    def reproduce_message(self, start_message, start_hash):
        h = self.h(start_message)
        if h == start_message:
            return start_message

        for col in range(0, self.columns):
            m = self.r(h, col)
            h = self.h(m)
            if h == start_hash:
                return m
