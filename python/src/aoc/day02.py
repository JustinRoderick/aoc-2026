from collections import Counter

def part1(data:str) -> int:
    programs = data.strip()
    distance = 0
    waypoints = {'r':0,'o':1,'y':2,'g':3,'b':4,'v':5}
    cur = 0
    
    for program in programs:
        if waypoints[program] > cur:
            distance += waypoints[program] - cur
            cur = waypoints[program]
        elif waypoints[program] < cur:
            distance += 6 - cur + waypoints[program]
            cur = waypoints[program]
        else:
            distance += 6
    
    return distance

def part2(data: str) -> int:
    c = Counter(data.strip())
    return part1(''.join(ch * c[ch] for ch in 'rvbgyo'))