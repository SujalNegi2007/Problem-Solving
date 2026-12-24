class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        # Try - 1 (Failed)
        """conc_one = 0
        conc_zero = 0
        data = []
        for i in range(len(nums)):
            if nums[i] == 1:
                conc_one += 1
                if conc_zero > 0:
                    data.append(conc_zero)
                    conc_zero = 0
            else:
                conc_zero += 1
                if conc_one > 0:
                    data.append(conc_one)
                    conc_one = 0
        if conc_one > 0:
            data.append(conc_one)
        elif conc_zero > 0:
            data.append(conc_zero)
        maximum = 0
        a = 0
        if nums[0] == 0:
            
        return temp2"""
        # Try - 2 (Failed)
        """maximum = 0
        a = 0
        while a < len(nums):
            b = a
            conc_ones = 0
            tries = k
            for i in range(len(nums)):
                if nums[i] == 1:
                    conc_ones += 1
                else:
                    if b <= 0:
                        if tries > 0:
                            tries -= 1
                            conc_ones += 1
                        else:
                            if conc_ones > maximum:
                                maximum = conc_ones
                    elif conc_ones > maximum:
                        maximum = conc_ones
                        conc_ones = 0
                        b -= 1
            if conc_ones > maximum:
                maximum = conc_ones
            a += 1
        return maximum"""
        # Try - 3 (Half Sucess)
        """maximum = 0
        for a in range(len(nums)):
            conc_ones = 0
            convert = k
            for i in range(len(nums)):
                if nums[i] == 1:
                    conc_ones += 1
                else:
                    if convert > 0:
                        if a > 0:
                            a -= 1
                            if maximum < conc_ones:
                                maximum = conc_ones
                            conc_ones = 0
                        else:
                            convert -= 1    
                            conc_ones += 1
                    else:
                        if maximum < conc_ones:
                            maximum = conc_ones
                        conc_ones = 0
            if maximum < conc_ones:
                maximum = conc_ones
        return maximum"""
        # Try - 4
        a = 0
        zeroes = 0
        maximum = 0
        for b in range(len(nums)):
            if nums[b] == 0:
                zeroes += 1
            while zeroes > k:
                if nums[a] == 0:
                    zeroes -= 1
                a += 1
            maximum = max(maximum, b-a+1)
        return maximum
