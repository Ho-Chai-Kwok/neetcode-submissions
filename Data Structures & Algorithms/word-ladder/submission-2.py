from collections import defaultdict
class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList:
            return 0
        nxt = defaultdict(list)
        wordList.append(beginWord)
        for word in wordList:
            for j in range (len(word)):
                pattern = word[:j] + "*" + word[j+1:]
                nxt[pattern].append(word)
        visited = set(beginWord)
        dq = deque([beginWord])
        res = 1
        while dq:
            for i in range (len(dq)):
                word = dq.popleft()
                if word == endWord:
                    return res
                for j in range (len(word)):
                    pattern = word[:j] + "*" + word[j+1:]
                    for nxtWord in nxt[pattern]:
                        if nxtWord not in visited:
                            visited.add(nxtWord)
                            dq.append(nxtWord)
            res += 1
        return 0



    