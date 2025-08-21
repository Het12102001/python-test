def candy_bruteforce(ratings):
    n = len(ratings)
    candies = [1] * n  # Step 1: each child gets 1

    changed = True
    while changed:
        changed = False
        for i in range(n):
            if i > 0 and ratings[i] > ratings[i-1] and candies[i] <= candies[i-1]:
                candies[i] = candies[i-1] + 1
                changed = True
            if i < n-1 and ratings[i] > ratings[i+1] and candies[i] <= candies[i+1]:
                candies[i] = candies[i+1] + 1
                changed = True

    return sum(candies)


# Example
ratings = [1, 0, 2]
print("Brute force:", candy_bruteforce(ratings))  # Output: 5

ratings2 = [1, 2, 2]
print("Brute force:", candy_bruteforce(ratings2))  # Output: 4
