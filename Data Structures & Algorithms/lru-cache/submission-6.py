class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.data = dict()
        self.age = []
        

    def get(self, key: int) -> int:
        if key not in self.data:
            return -1
        
        self.age.remove(key)
        self.age.append(key)
        return self.data[key]
        

    def put(self, key: int, value: int) -> None:
        if key in self.data:
            self.data[key] = value
            self.age.remove(key)
            self.age.append(key)
        elif len(self.age) == self.capacity:
            key_to_remove = self.age.pop(0)
            del self.data[key_to_remove]
            self.data[key] = value
            self.age.append(key)
        else:
            self.data[key] = value
            self.age.append(key)
        
