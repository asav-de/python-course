# def binary_search(arr, target):
#     left, right = 0, len(arr) - 1

#     while left <= right:
#         mid = (left + right) // 2

#         if arr[mid] == target:
#             return mid
#         elif arr[mid] < target:
#             left = mid + 1
#         else:
#             right = mid - 1

#     return -1  # элемент не найден


# Пример использования
# numbers = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19]
# result = binary_search(numbers, 13)
# print(result)  # 6 (индекс числа 13)

# Definition for singly-linked list.
# from typing import Optional


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
# class Solution:
#     def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
#         head: ListNode = ListNode(0, None)
#         current: ListNode = head

#         while list1 and list2:
#             if list1.val <= list2.val:
#                 current.next = list1
#                 list1 = list1.next
#             else:
#                 current.next = list2
#                 list2 = list2.next
#             current = current.next
        
#         current.next = list1 if list1 else list2

#         return head.next

# from collections import defaultdict
# from typing import List
# from collections import deque



# class Solution:
#     def specialNodes(self, n: int, edges: List[List[int]], x: int, y: int, z: int) -> int:
#         graph = defaultdict(list)
#         for u, v in edges:
#             graph[u].append(v)
#             graph[v].append(u)
        
#         dist_x = self.bfs(n, graph, x)
#         dist_y = self.bfs(n, graph, y)
#         dist_z = self.bfs(n, graph, z)

#         unique: int = 0

#         for u in range(n):
#             triple: list[int] = [dist_x[u], dist_y[u], dist_z[u]]
#             triple.sort()
#             a, b, c, = triple
#             if a**2 + b**2 == c**2:
#                 unique += 1

#         return unique


#     def bfs(self, n: int, graph: dict[int,list[int]], start) -> list[int]:
#         dist: list[int] = [-1] * n
#         dist[start] = 0
#         queue: deque[int] = deque([start])

#         while queue:
#             current = queue.popleft()       
#             for v in graph[current]:       
#                 if dist[v] == -1:           
#                     dist[v] = dist[current] + 1   
#                     queue.append(v)         

#         return dist



# from typing import Counter


# def groupAnagrams(strs: list[str]) -> list[list[str]]:
#     group: dict[str,list[str]] = {}
#     for word in strs:
#         key = "".join(sorted(word))
#         if key not in group:
#             group[key] = []
#         group[key].append(word)
#     return list(group.values())

        
    

# strs: list[str] = ["act","pots","tops","cat","stop","hat"]
# print(groupAnagrams(strs))


# def topKFrequent(nums: list[int], k: int) -> list[int]:
#         c = Counter(nums)
#         top_k = c.most_common(k)
#         elements = [item for item, count in top_k]
#         return elements

# top = topKFrequent([1,2,2,3,3,3], 2)
# print(top)

# def decode(s: str) -> list[str]:
#     decoded_string: list[str] = []
#     pos = 0
#     while pos < len(s):
#         hash_pos = s.index('#', pos)
#         length_str = s[pos:hash_pos]
#         length = int(length_str) 
#         word = s[hash_pos + 1 : hash_pos + 1 + length]
#         pos = hash_pos + 1 + length
#         decoded_string.append(word)
#     return decoded_string

# s = "5#hello5#world"
# print(decode(s))


# def productExceptSelf(nums: list[int]) -> list[int]:
#     res: list[int] = []
#     right = 1
#     left = 1

#     for i in range(len(nums)):
#         res.append(right)
#         right *= nums[i]

#     for i in range(len(nums) -1, -1, -1):
#         res[i] *= left
#         left *= nums[i]
    
#     return res

# nums = [1,2,3,4]
# print(productExceptSelf(nums))

# matrix: list[list[str]] = [["1","2",".",".","3",".",".",".","."],["4",".",".","5",".",".",".",".","."],[".","9","8",".",".",".",".",".","3"],["5",".",".",".","6",".",".",".","4"],[".",".",".","8",".","3",".",".","5"],["7",".",".",".","2",".",".",".","6"],[".",".",".",".",".",".","2",".","."],[".",".",".","4","1","9",".",".","8"],[".",".",".",".","8",".",".","7","9"]]

# rows = [set() for _ in range(9)]
# cols = [set() for _ in range(9)]
# boxes = [set() for _ in range(9)]
# curr: str = ""

# for i in range(len(matrix)):
#     for j in range(len(matrix[i])):
#         curr = matrix[i][j]
#         if curr.isdigit():
#             box_index = (i // 3) * 3 + (j // 3)
#             if curr in rows[i] or curr in cols[j] or curr in boxes[box_index]:
#                 print(False)
#                 exit()
#             else:
#                 rows[i].add(curr)
#                 cols[j].add(curr)
#                 boxes[box_index].add(curr)
# print(True)


# def longestConsecutive(nums: list[int]) -> int:
#     s: set = set(nums)
#     longest = 0
#     for num in s:
#         if num - 1 not in s:
#             current = num
#             length = 1
#             while (current + 1) in s:
#                 current = current + 1
#                 length = length + 1
#             longest = max(longest, length)
#     return longest


# nums = [1, 4, 2, 0, 3]
# print(longestConsecutive(nums))
# longestConsecutive(nums)


# def isPalindrome(s: str) -> bool:
#     cleaned: str = ""
#     for ch in s.lower():
#         if ch.isalnum():
#             cleaned += ch
    
#     return cleaned == cleaned[::-1]

# s = "Was it a car or a cat I saw?"

# print(isPalindrome(s))

# def twoSum(numbers: list[int], target: int) -> list[int]:
#     res = []
#     left = 0
#     right = len(numbers) - 1
#     while True:
#         two_sum = numbers[left] + numbers[right]
#         if two_sum > target:
#             right -= 1
#         elif two_sum < target:
#             left += 1
#         else:
#             res.append(left + 1)
#             res.append(right + 1)
#             return res
    
        
# numbers = [1,2,4,5]
# print(twoSum(numbers, 6))

# def threeSum(nums: list[int]) -> list[list[int]]:
#     res: list[list] = []
#     s = set()
#     for i in range(len(nums)):
#         for j in range(i+1, len(nums)):
#             for k in range(j+1,len(nums)):
#                 if nums[i] + nums[j] + nums[k] == 0:
#                     triplet = (nums[i], nums[j], nums[k])
#                     triplet = tuple(sorted(triplet))
#                     if triplet not in s:
#                         s.add(triplet)
#                         res.append(list(triplet))
                   
#     return res

# def threeSum(nums: list[int]) -> list[list[int]]:
#     nums.sort()
#     res: list[list] = []
#     s = set()
    
#     for i in range(len(nums)):
#         left = i + 1
#         right = len(nums) - 1
#         while left < right:
#             sum_trip = nums[i] + nums[right] + nums[left]
#             if sum_trip > 0:
#                 right -= 1
#             elif sum_trip < 0:
#                 left += 1
#             else:
#                 triplet = (nums[i], nums[right], nums[left])
#                 left += 1
#                 right -= 1
#                 if triplet not in s:
#                     s.add(triplet)
#                     res.append(list(triplet))
#     return res


# nums = [-1,0,1,2,-1,-4]
# print(threeSum(nums))

# def maxArea(heights: list[int]) -> int:
#     res: list[int] = []
#     for i in range(len(heights)):
#         for j in range(i + 1, len(heights)):
#             res.append((j-i) * min(heights[i], heights[j]))
#     return max(res)

# height = [1,7,2,5,4,7,3,8]
# print(maxArea(height))

# def maxArea(heights: list[int]) -> int:
#     right = len(heights) - 1
#     left = 0
#     largest = 0
#     while left < right:
#         h_left = heights[left]
#         h_right = heights[right]
#         length = right - left
#         if length * min(h_left, h_right) > largest:
#             largest = length * min(h_left, h_right)
#         if h_left < h_right:
#             left += 1
#         else:
#             right -= 1
#     return largest


# height = [1,7,2,5,4,7,3,8]
# print(maxArea(height))

# def trap(height: list[int]) -> int:
#     left_max = 0
#     right_max = 0
#     left = 0
#     right = len(height) - 1
#     volume: int = 0
    
#     while left < right:
#         if height[left] <= height[right]:
#             left_max = max(left_max, height[left])
#             volume += left_max - height[left]
#             left += 1
#         else:
#             right_max = max(right_max, height[right])
#             volume += right_max - height[right]
#             right -= 1

        
#     return volume

# height = [0,2,0,3,1,0,1,3,2,1]
# print(trap(height))

# def maxProfit(prices: list[int]) -> int:
#     min_price = float('inf')
#     profit = 0
#     for i in range(len(prices)):
#         if prices[i] < min_price:
#             min_price = prices[i]
#         elif prices[i] - min_price > profit:
#             profit = prices[i] - min_price

#     return profit



# prices = [10,9,8,7,6,5,5,4,3,2,2,1,0]
# print(maxProfit(prices))

# def lengthOfLongestSubstring(s: str) -> int:
#     sub = set()
#     count, l = 0, 0
#     for r in range(len(s)):
#         while s[r] in sub:
#             sub.remove(s[l])
#             l += 1
#         sub.add(s[r])
#         count = max(count, len(sub))
#     return count 

# s = "dvdf"
# print(lengthOfLongestSubstring(s))

# import string


# def characterReplacement(s: str, k: int) -> int:
#     counts: dict[str, int] = {}
#     count = 0
#     l = 0

#     for r, ch in enumerate(s):
#         counts[ch] = counts.get(ch, 0) + 1

#         while (r - l + 1) - len(counts) > k:
#             counts[s[l]] -= 1
#             if counts[s[l]] == 0:
#                 del counts[s[l]]
#             l += 1

#         count = max(count, r - l + 1)

#     return count

# def characterReplacement(s: str, k: int) -> int:
#     counts: dict[str, int] = {}
#     count, l = 0, 0
#     for r in range(len(s)):
#         counts[s[r]] = counts.setdefault(s[r], 0) + 1

#         while (r - l + 1) - max(counts.values()) > k:
#             counts[s[l]] -= 1
#             if counts[s[l]] == 0:
#                 del counts[s[l]]
#             l += 1
#         count = max(count, r - l + 1)

    
#     return count

# s = "AAABABB"
# k = 1
# print(characterReplacement(s,k))


# def checkInclusion(s1: str, s2: str) -> bool:
#     sub: dict[str, int] = {}
#     need: dict[str, int] = {}

#     for ch in s1:
#         need[ch] = need.get(ch, 0) + 1

#     l = 0
#     for r in range(len(s2)):
#         sub[s2[r]] = sub.get(s2[r], 0) +1

#         while (r - l + 1) > len(s1):
#             sub[s2[l]] -= 1
#             if sub[s2[l]] == 0:
#                 del sub[s2[l]]
#             l += 1
#         if sub == need:
#             return True
#     return False
    
# s1 = "abc"
# s2 = "lecabee"
# print(checkInclusion(s1,s2))


# def minWindow(s: str, t: str) -> str:
#     must_be = {}
#     window = {}
#     res = None

#     for ch in t:
#         must_be[ch] = must_be.get(ch, 0) + 1

#     l = 0

#     for r in range(len(s)):
#         window[s[r]] = window.get(s[r], 0) + 1
#         while all(window.get(ch, 0) >= must_be[ch] for ch in must_be):
#             if res is None or (r - l + 1) < len(res):
#                 res = s[l:r+1]
#             window[s[l]] -= 1
#             if window[s[l]] == 0:
#                 del window[s[l]]
#             l += 1

#     return res or ""

# s = "OUZODYXAZV"
# t = "XYZ"
# print(minWindow(s,t))

# from collections import deque


# def maxSlidingWindow(nums: list[int], k: int) -> list[int]:
#     res = []
#     dq = deque()

#     for r in range(len(nums)):
        
#         while dq and nums[r] >= nums[dq[-1]]:
#             dq.pop()

#         dq.append(r)
        
#         if dq[0] <= r - k:
#             dq.popleft()

#         if r >= k - 1:
#             res.append(nums[dq[0]])
#     return res
    
# nums = [5, 1, 4]
# k=2
# #k = 3

# print(maxSlidingWindow(nums, k))



# def isValid(s: str) -> bool:
#     s = s.strip()
#     stack = []
#     mirror = {
#         '(': ')',
#         ')': '(',
#         '[': ']',
#         ']': '[',
#         '{': '}',
#         '}': '{',
#     }
#     openers = {'(', '[', '{'}
#     for ch in s:
#         if ch in openers:
#             stack.append(ch)
#         else:
#             if not stack:
#                 return False
#             top = stack.pop()
#             if mirror[top] != ch:
#                 return False
#     return len(stack) == 0

# s = "([{}])]"
# print(isValid(s))

class MinStack:

    def __init__(self):
        self.items = []
        self.mins = []
        
    def push(self, val: int) -> None:
        self.items.append(val)
        if not self.mins or val < self.mins[-1]:
            self.mins.append(val)
        else:
            self.mins.append(self.mins[-1])

    def pop(self) -> None:
        self.items.pop()
        self.mins.pop()

    def top(self) -> int:
        return self.items[-1]

    def getMin(self) -> int:
        return self.mins[-1]

minStack: MinStack = MinStack()
minStack.push(1)
minStack.push(2)
minStack.push(0)
print(minStack.getMin())
print(minStack.pop())
print(minStack.top())   
print(minStack.getMin())