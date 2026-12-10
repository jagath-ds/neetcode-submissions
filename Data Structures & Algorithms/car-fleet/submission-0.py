class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pair = sorted(zip(position,speed),reverse =True)
        lead_time=0
        fleet=0
        for pos,spd in pair:
            time = (target-pos)/spd
            if time > lead_time:
                fleet+=1
                lead_time = time
        return fleet

