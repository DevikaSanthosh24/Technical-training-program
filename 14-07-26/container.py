height = [1,8,6,2,5,4,8,3,7]

left = 0
right = len(height) - 1
maxArea = 0

while left < right:
    currentArea = min(height[left], height[right]) * (right - left)

    if currentArea > maxArea:
        maxArea = currentArea

    if height[left] < height[right]:
        left += 1
    else:
        right -= 1

print("Maximum Area =", maxArea)
"""int left = 0;
        int right = height.size() - 1;
        int maxArea = 0;

        while (left < right) {
            int currentArea = min(height[left], height[right]) * (right - left);
            maxArea = max(maxArea, currentArea);

            if (height[left] < height[right]) {
                left++;
            } else {
                right--;
            }
        }"""