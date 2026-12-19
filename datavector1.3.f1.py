import sys

import math

try:
    fN = int(sys.argv[3])
    
except:
    print("third argument should be an integer for the feature depth.")
    
    quit()

def matrixProduct(A, B):
    
    C = []
    
    index = 0
    
    for i,bR in enumerate(A):
        C.append([])
        
        for i_a0,a in enumerate(A):
            c = 0
            
            for i_a1,a_1 in enumerate(A[i_a0]):
                c += a_1 * B[i_a1][i_a0]
                
            C[i].append(c)
            
    return C
    
    
def matrixTrans(A):
    
    C = []
    
    for i,aR in enumerate(A[0]):
        C.append([])
        
        for i_a,a in enumerate(A):
            C[i].append(A[i_a][i])
            
    return C
    
    
def Ltwo(alpha):
    
    rVal = 0
    
    for a in alpha:
        rVal += pow(a,2)
        
    rVal = pow(rVal,0.5)
    
    return rVal
    
    
def readText(filepath):
    
    try:
        foxtrot = open(filepath,"ab")
        
    except:
        print("file read error.")
        quit()
        
    fL = foxtrot.tell()
    
    foxtrot.close()
    
    foxtrot = open(filepath,"rb")
    
    alpha = ""
    
    index = 0
    
    while index < fL:
        
        foxtrot.seek(index,0)
        
        c = foxtrot.read(1)
        
        if int.from_bytes(c,"big") <= 122:
        
            c = c.decode("utf-8")
        
            alpha += c
        
        index += 1
        
    foxtrot.close()
        
    return alpha
    
    
def textVocab(alpha):
    
    aL = len(alpha)
    
    vocab = []
    vCount = []
    
    i_0 = 0
    i_1 = 1
    
    while i_0 < aL and i_1 <= aL:
        
        if i_1 == aL or (ord(alpha[i_1]) < 65) or (ord(alpha[i_1]) > 90 and ord(alpha[i_1]) < 97):
            
            if not(alpha[i_0:i_1] in vocab):
                vocab.append(alpha[i_0:i_1])
                vCount.append([0])
            
            for i_v,v in enumerate(vocab):
                
                if alpha[i_0:i_1] == v:
                    
                    vCount[i_v][0] += 1
                    
                    break
            
            i_0 = i_1 + 1
                
            while i_0 < aL and ((ord(alpha[i_0]) < 65) or (ord(alpha[i_0]) > 90 and ord(alpha[i_0]) < 97)):
                    
                i_0 += 1
                
            i_1 = i_0
            
        i_1 += 1
        
    return [vocab,vCount]
    
def textVector(vocab,text):
    
    aL = len(text)
    
    vectors = []
    
    i = 0
    i_0 = 0
    i_1 = 1
    
    while i_0 < aL and i_1 <= aL:
        
        if i_1 == aL or (not(ord(text[i_1]) == 32) and (ord(text[i_1]) < 65) or (ord(text[i_1]) > 90 and ord(text[i_1]) < 97)):
            
            vectors.append([])
            
            for v in vocab:
                vectors[i].append(0)
            
            i_2 = i_0
            i_3 = i_0 + 1
    
            while i_2 < i_1 and i_3 <= i_1:
        
                if i_3 == i_1 or (ord(text[i_3]) < 65) or (ord(text[i_3]) > 90 and ord(text[i_3]) < 97):
                    
                    for i_v,v in enumerate(vocab):
                
                        if text[i_2:i_3] == v:
                    
                            vectors[i][i_v] += 1
                    
                            break
            
                    i_2 = i_3 + 1
                
                    while i_2 < i_1 and ((ord(text[i_2]) < 65) or (ord(text[i_2]) > 90 and ord(text[i_2]) < 97)):
                    
                        i_2 += 1
                
                    i_3 = i_2
            
                i_3 += 1
            
            i_0 = i_1 + 1
                
            while i_0 < aL and ((ord(text[i_0]) < 65) or (ord(text[i_0]) > 90 and ord(text[i_0]) < 97)):
                    
                i_0 += 1
            
            i += 1
            
            i_1 = i_0
            
        i_1 += 1
    
    return vectors
    
alphaVar = readText(sys.argv[1])

independentVar = readText(sys.argv[2])

bravoVar = textVocab(alphaVar)

bravoIVar = textVocab(independentVar)

bravo = []

for a in bravoVar[0]:
    bravo.append(a)

#for b in bravoIVar[0]:
#    if not(b in bravo):
#        bravo.append(b)
        
print(f"size of vocabulary: {len(bravo)}")

def val(array,text,feature,i):

    vectors = textVector(array,text)
    
    if i < 1:
        print(f"lexical groups: {len(vectors)}")
    
    if len(vectors) == 1:
        L = Ltwo(vectors[0]) * feature
        theta = math.acos(vectors[0][0]/L)
        
        return [theta,L * math.cos(theta)]
        
    vL = len(vectors)

    vProduct = Ltwo(vectors[0]) * feature
    
    v1 = Ltwo(vectors[1])
    
    #print(vectors[0:5])
    
    theta = 0
    
    if vProduct < v1:
        theta = math.acos(vProduct/v1)
    elif v1 < vProduct:
        theta = math.acos(v1/vProduct)
    
    vProduct = vProduct * v1 * math.cos(theta)
    
    
    i_1 = 2

    while i_1 < vL:
        if vProduct == 0:
            vProduct = 1
        L = Ltwo(vectors[i_1]) * feature
        
        #print(f"{vProduct}, {L}")
        
        if vProduct < L:
            theta = math.acos(vProduct/L)
        elif L < vProduct:
            theta = math.acos(L/vProduct)
        else:
            theta = 0
    
        vProduct *= L * math.cos(theta)
        
        i_1 += 1
        
    return [theta,vProduct]

index = 0

vP0 = [0,1]
vP1 = [0,1]

while index < fN:
    vP0 = val(bravo,alphaVar,vP0[1],index)

    vP1 = val(bravo,independentVar,vP1[1],index)
    
    index += 1

print(f"L^2 _0 = {vP0[1]}\nL^2 _1 = {vP1[1]}")

print(f"theta _0 = {vP0[0]}\ntheta _1 = {vP1[0]}")

print(f"theta = {vP0[0] - vP1[0]}")