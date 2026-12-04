class TimeMap:

    def __init__(self):
        self.store = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.store[key].append([timestamp, value]) 


    def get(self, key: str, timestamp: int) -> str:
        tar = self.store[key]
        l = 0 
        r = len(tar)-1
        res = ""
        while l <= r : 
            m = l + (r-l)//2 
            
            if tar[m][0] <= timestamp: 
                res = tar[m][1]
                l = m + 1 
            else: 
                r = m - 1 
        
        return res 
