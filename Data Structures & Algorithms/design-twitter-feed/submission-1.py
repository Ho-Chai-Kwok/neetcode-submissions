class Twitter:
    # User1 : Follows : [1,2]
    # User1 : Contains Feed(10)
    from collections import defaultdict
    def __init__(self):
        self.count = 0
        self.followMap = defaultdict(set)
        self.tweetMap = defaultdict(list)

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweetMap[userId].append((self.count ,tweetId))
        if len(self.tweetMap[userId]) > 10:
            self.tweetMap[userId].pop(0)
        # Newer Tweets have more negative values
        self.count -= 1

    def getNewsFeed(self, userId: int) -> List[int]:
        res = []
        minHeap = []
        self.followMap[userId].add(userId)
        for followeeId in self.followMap[userId]:
            if followeeId in self.tweetMap:
                index = len(self.tweetMap[followeeId]) -1
                count, tweetId = self.tweetMap[followeeId][index]
                heapq.heappush(minHeap, [count,tweetId, followeeId, index-1]) 

        while minHeap and len(res) < 10:
            count, tweetId, followeeId, nextIndex = heapq.heappop(minHeap)
            res.append(tweetId)
            if nextIndex >= 0:
                new_count, new_tweetId = self.tweetMap[followeeId][nextIndex]
                heapq.heappush(minHeap, [new_count, new_tweetId, followeeId, nextIndex-1])
        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        self.followMap[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.followMap[followerId]:
            self.followMap[followerId].remove(followeeId)
        
