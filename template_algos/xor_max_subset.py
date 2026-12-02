def max_subset_xor(arr):
    basis = [0] * 30

    for x in arr:
        while x:
            i = x.bit_length() - 1

            if basis[i] == 0:
                basis[i] = x
                break

            x ^= basis[i]

    ans = 0

    for x in reversed(basis):
        ans = max(ans, ans ^ x)

    return ans