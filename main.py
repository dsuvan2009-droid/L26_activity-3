class pair_element:
    def sum1(self, num, target):
        lookup = {}
        for i, n in enumerate(num):
            if target - n in lookup:
                return (lookup[target - n], i)
            lookup[n] = i
        return None

value = int(input("Enter the sum for which you want to find pairs: "))
result = pair_element().sum1((10,20,30,40,50,60,70),value)
if result:
    print("Index 1 = %d, Index 2 = %d" % result)
else:
    print("No pair found that adds up to the target sum.")
