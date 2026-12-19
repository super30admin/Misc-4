'''
84 Largest Rectangle In Histogram
https://leetcode.com/problems/largest-rectangle-in-histogram/

Given an array of integers heights representing the histogram's bar height where the width of each bar is 1, return the area of the largest rectangle in the histogram.

Example 1:
Input: heights = [2,1,5,6,2,3]
Output: 10
Explanation: The above is a histogram where width of each bar is 1.
The largest rectangle is shown in the red area, which has an area = 10 units.

Example 2:
Input: heights = [2,4]
Output: 4

Constraints:
1 <= heights.length <= 10^5
0 <= heights[i] <= 10^4

Solution:
1. Brute Force
Steps:
    1. Initialize max area tracker.
    2. Fix each bar `i` as the right edge of a rectangle.
    3. Go back to every left bar from i, tracking the min height from right
       to left. (Min height since we can only form a rectangle from right
       to left bar using a bar with the least height in that range)
    4. Compute are = height * width at each expansion and update the global max.
    5. Return the maximum area found.
https://youtu.be/Ozr1wl_rPAY?t=2737
Time: O(N^2), Space: O(1) (TLE error)

2. Montonic Stack 1 (L->R and R->L traversal of array)
(easier to understand but uses slightly more time and space)

For each current bar (with index i), the algorithm uses a monotonic increasing stack to find the nearest strictly smaller bar on both sides of every index i, defining the maximum valid width for the current bar (of height heights[i]).

Step 1 (Right Boundaries): Traverses right-to-left to populate right[i] with the index of the first shorter bar to the right (or N if none exists).
Each element is pushed once and popped at most once → O(2N)

Note: You will notice that stack elements are always arranged  in increasing
order of heights (hence monotonic increasing stack)
heights[stack[0]] <= heights[stack[1]] <= ... <= heights[stack[-1]]

Step 2 (Left Boundaries): Traverses left-to-right to populate left[i] with the index of the first shorter bar to the left (or -1 if none exists).
Each element is pushed once and popped at most once → O(2N)

Step 3 (Area Calculation): Evaluates heights[i] * (right[i] - left[i] - 1) for each bar and returns the maximum result.
Iterates through N elements once → O(N)

Time: O(5N), Space: O(3N)
https://youtu.be/ysy1o-QEj3k?t=230

3. Monotonic Stack 21(L->R traversal of array)
(harder to understand but uses less time and space)

We go through each bar and keep track of increasing heights using a stack.
When we find a shorter bar, we pop from the stack and calculate the largest area using the popped height. At the end, we do the same for all remaining items in the stack to find the largest rectangle.

Note: You will notice that stack elements are always arranged  in increasing
order of heights (hence monotonic increasing stack)
heights[stack[0]] <= heights[stack[1]] <= ... <= heights[stack[-1]]

Time: O(N), Space: O(N)

https://youtu.be/Ozr1wl_rPAY?t=3293 (lecture solution)
https://youtu.be/Ozr1wl_rPAY?t=3943 (dry run)


Comparison of 3-Pass vs. Single-Pass Monotonic Stack Approaches:
+---------------+------------------------+------------------------+

| Aspect        | 3-Pass                 | Single-Pass            |
+===============+========================+========================+

| Stack Type    | Monotonic Increasing   | Monotonic Increasing   |
+---------------+------------------------+------------------------+

| Resolves      | Current `i` (post-pop) | Popped `stack[-1]`     |
+---------------+------------------------+------------------------+

| `stack[-1]`   | Nearest smaller bar    | Bar closed by `i`      |
+---------------+------------------------+------------------------+

| Pop Condition | `h <= heights[top]`    | `h < heights[top]`     |
+---------------+------------------------+------------------------+

| Complexity    | O(N) time / O(3N) aux  | O(N) time / O(N) aux   |
+---------------+------------------------+------------------------+

'''
from typing import List
from collections import defaultdict


def largestRectangleArea_bruteForce(heights: List[int]) -> int:
    ''' Time: O(N^2), Space: O(1) '''
    if not heights:
        return 0
    N = len(heights)
    area = -float('inf') # global max
    for i in range(N): # O(N)
        h = heights[i] # right bar
        for j in range(i,-1,-1): # explore all left bars, O(N)
            h = min(h, heights[j])
            width = i-j+1
            a = h*width
            area = max(a, area)
    return area

def largestRectangleArea_Stack1(heights: List[int]) -> int:
    ''' Time: O(5N), Space: O(3N) '''

    N = len(heights)

    right = [None]*N # index of the smaller bar on right
    left = [None]*N  # index of the smaller bar on left

    # nearest smaller bar to the right of current bar
    stack = []
    for i in range(N-1,-1,-1): # O(2N)
        h = heights[i] # height of current  bar

        # if right bar height >= current bar's height,
        # remove bar from stack
        while stack and h <= heights[stack[-1]]:
            stack.pop()
        right[i] = stack[-1] if stack else N
        stack.append(i)

    # nearest smaller bar to the left of current bar
    stack = []
    for i in range(N): # O(2N)
        h = heights[i] # height of current  bar

        # if left bar height >= current bar's height,
        # remove bar from stack
        while stack and h <= heights[stack[-1]]:
            stack.pop()
        left[i] = stack[-1] if stack else -1
        stack.append(i)

    # compute largest rectangle
    max_area = 0
    for i in range(N): # O(N)
        h = heights[i]
        w = right[i] - left[i] - 1
        a = h*w
        max_area = max(max_area, a)
    return max_area

# my previous implementation of monotonic stack 2
# def largestRectangleArea_Stack2(heights: List[int]) -> int:
#     ''' Time: O(N), Space: O(N) '''
#     if not heights:
#         return 0
#     N = len(heights)
#     stack = []
#     stack.append(-1)
#     max_area = 0
#     i = 0
#     while i < N:
#         h = heights[i]
#         if stack[-1] == -1 or h > heights[stack[-1]]:
#             stack.append(i)
#             i += 1
#         else:
#             k = stack.pop()
#             this_area = heights[k] * (i - stack[-1] - 1)
#             max_area = max(max_area, this_area)

#     # At this point, set i = N
#     i = N
#     while len(stack) > 1:
#         k = stack.pop()
#         this_area = heights[k] * (i - stack[-1] - 1)
#         max_area = max(max_area, this_area)
#     return max_area

def largestRectangleArea_Stack2(heights: List[int]) -> int:
    ''' Time: O(N), Space: O(N) '''

    N = len(heights)

    max_area = 0
    stack = [-1, 0] # push the sentinel (-1) and the 0th index (1st bar)
    peek = -1
    for i in range(1, N):
        this = heights[i] # current height

        # push to stack if this bar's height is greater
        # than left bar height
        if this > heights[stack[peek]]:
            stack.append(i)
        else:
            # Left bar is taller. Resolve all bars on the left that are taller
            # than or equal to the current bar
            while stack[peek] != -1 and this <= heights[stack[peek]]:
                # compute the area formed by the left bar
                # with the right edge at i and
                # left edge at left of the left bar (index
                # below top of stack)
                ind = stack.pop() # left bar (top of stack)
                h = heights[ind]
                # right and left edges of left bar
                right, left = i, stack[peek]
                width = right - left - 1
                max_area = max(h*width, max_area)
            stack.append(i)

    # if stack is not empty resolve the elements of the stack
    while stack[peek] != -1:
        ind = stack.pop()
        h = heights[ind]
        # right and left edges
        right, left = N, stack[peek]
        width = right - left - 1
        max_area = max(h*width, max_area)

    return max_area

def run_tests():
    tests = [([2,1,5,6,2,3], 10),
             ([2,4], 4),
    ]
    for test in tests:
        heights, ans = test[0], test[1]
        print(f"\nheights = {heights}")
        for method in ['brute-force', 'monotonic-stack1', 'monotonic-stack2']:
            if method == 'brute-force':
                area = largestRectangleArea_bruteForce(heights)
            elif method == 'monotonic-stack1':
                area = largestRectangleArea_Stack1(heights)
            elif method == 'monotonic-stack2':
                area = largestRectangleArea_Stack2(heights)
            print(f"Method {method}: max area = {area}")
            passed = (ans == area)
            assert passed == True, f"Test case failed, expected = {ans}"
            print(f"Pass: {passed}")
    print(f"\nDONE")

run_tests()