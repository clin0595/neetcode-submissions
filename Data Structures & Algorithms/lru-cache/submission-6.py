class LRUCache:

    def __init__(self, capacity: int):
        self.od = OrderedDict() # can use move_to_end()
        self.capacity = capacity

    def get(self, key: int) -> int:
        if key not in self.od:
            return -1
        else:
            self.od.move_to_end(key)
            return self.od[key]

    def put(self, key: int, value: int) -> None:
        if key in self.od:
            self.od[key]= value
            self.od.move_to_end(key)
            return 
        
        if len(self.od) >= self.capacity:
            self.od.popitem(last=False)
        
        self.od[key] = value