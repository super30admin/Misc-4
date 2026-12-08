class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        max_area = 0

        # Add a zero at the end to process all remaining bars
        heights.append(0)

        for i, height in enumerate(heights):

            # A smaller height means the previous taller bars cannot extend further
            while stack and heights[stack[-1]] > height:
                h = heights[stack.pop()]

                # Find the width using the previous smaller bar
                if stack:
                    width = i - stack[-1] - 1
                else:
                    width = i

                max_area = max(max_area, h * width)

            stack.append(i)

        return max_area


# Explanation:
# I use a stack to remember the indexes of bars while moving from left to right.
# The stack keeps the bars in increasing order of their heights.
# When I find a shorter bar, I know the previous taller bar cannot continue any further to the right.
# I remove that taller bar and calculate its rectangle using its height and the width it can cover.
# I keep updating the maximum area and return the largest rectangle after checking all the bars.

# Time Complexity: O(n) - Each bar is pushed into and removed from the stack at most once.
# Space Complexity: O(n) - In the worst case, the stack can store all bar indexes.