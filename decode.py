import sys
 
MOD = 1010101
 
for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
 
    parts = line.split()
    M = parts[0]
    A = parts[1]
    B = parts[2]
 
    lenM = len(M)
    lenA = len(A)
    lenB = len(B)
 
    dp = []
    for j in range(lenA):
        fila = []
        for k in range(lenB):
            fila.append(0)
        dp.append(fila)
 
    dp[0][0] = 1
 
    for i in range(lenM):
        nueva_dp = []
        for j in range(lenA):
            fila = []
            for k in range(lenB):
                fila.append(0)
            nueva_dp.append(fila)
 
        for j in range(lenA):
            for k in range(lenB):
                if dp[j][k] == 0:
                    continue
 
                formas = dp[j][k]
 
                if M[i] == A[j]:
                    siguiente_j = (j + 1) % lenA
                    nueva_dp[siguiente_j][k] = (nueva_dp[siguiente_j][k] + formas) % MOD
 
                if M[i] == B[k]:
                    siguiente_k = (k + 1) % lenB
                    nueva_dp[j][siguiente_k] = (nueva_dp[j][siguiente_k] + formas) % MOD
 
        dp = nueva_dp
 
    print(dp[0][0])