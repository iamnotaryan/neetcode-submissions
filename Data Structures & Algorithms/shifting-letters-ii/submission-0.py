class Solution:
    def shiftingLetters(self, s: str, shifts: List[List[int]]) -> str:
        n = len(s)
        diff = [0]*(n+1)
        for start,end,dirn in shifts:
            x= 1 if dirn ==1 else -1
            diff[start] += x
            diff[end+1] -= x
        
        chars = list(s)
        shift = 0
        for i in range(n):
            shift += diff[i]
            shift %= 26
            chars[i] = chr((ord(chars[i])-ord('a')+shift)%26 + ord('a'))
        return ''.join(chars)