"""
You are given an array prices where prices[i] is the 
price of a given stock on the ith day.

You want to maximize your profit by choosing a single day to buy one stock 
and choosing a different day in the future to sell that stock.

Return the maximum profit you can achieve from this transaction. 
If you cannot achieve any profit, return 0.
"""

def maxProfit(self, prices: List[int]) -> int:
  """
    Time: O(n)
    Space: O(1)
  """
  maxdiff = 0
  minval = prices[0] #min val encountered thusfar
  
  for val in prices[1:]:
    #if the current val is less than the current one, no need to calc diff
    if val <= minval:
      minval = val
    else:
      #calc difference from minimum found thusfar from current val
      maxdiff = max(val - minval, maxdiff)
      
  return maxdiff