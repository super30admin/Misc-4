class TopVotedCandidate:

    def __init__(self, persons: List[int], times: List[int]):
        self.times = times
        self.leaders = []
        votes = {}
        leader = -1
        max_votes = 0

        # Keep track of the leader after every vote
        for person in persons:
            votes[person] = votes.get(person, 0) + 1

            if votes[person] >= max_votes:
                max_votes = votes[person]
                leader = person

            self.leaders.append(leader)

    def q(self, t: int) -> int:
        # Find the last voting time that is less than or equal to t
        left = 0
        right = len(self.times) - 1

        while left <= right:
            mid = (left + right) // 2

            if self.times[mid] <= t:
                left = mid + 1
            else:
                right = mid - 1

        return self.leaders[right]


# Explanation:
# I count the votes for each person as I go through the voting times.
# After every vote, I save who is currently leading in a separate list.
# If two people have the same number of votes, I choose the person who received the latest vote.
# When q(t) is called, I use binary search to find the last voting time that is not greater than t.
# I return the leader saved at that position instead of counting all the votes again.

# Time Complexity: O(n) for initialization and O(log n) for each query.
# Space Complexity: O(n) - I store the voting times, vote counts, and leaders.