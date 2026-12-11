Combine all role permission sets, then subtract permissions denied by ANY supplied role. Unknown roles grant and deny nothing. Return a sorted list. DENIES override grants regardless of role order.
