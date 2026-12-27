P="212222 222122 222221 121223 121322 131222 122213 122312 132212 221213 221312 231212 112232 122132 122231 113222 123122 123221 223211 221132 221231 213212 223112 312131 311222 321122 321221 312212 322112 322211 212123 212321 232121 111323 131123 131321 112313 132113 132311 211313 231113 231311 112133 112331 132131 113123 113321 133121 313121 211331 231131 213113 213311 213131 311123 311321 331121 312113 312311 332111 314111 221411 431111 111224 111422 121124 121421 141122 141221 112214 112412 122114 122411 142112 142211 241211 221114 413111 241112 134111 111242 121142 121241 114212 124112 124211 411212 421112 421211 212141 214121 412121 111143 111341 131141 114113 114311 411113 411311 113141 114131 311141 411131 211412 211214 211232 2331112".split()
assert len(P)==107
FNC1=102
def encode(text):
    """Code 128 modules (bar, space, ... widths). '~' = FNC1. Uses C for digit pairs, else B."""
    toks=[];i=0
    while i<len(text):
        if text[i]=='~': toks.append(('F',None)); i+=1
        elif text[i:i+2].isdigit() and len(text[i:i+2])==2:
            # run of digits
            j=i
            while j<len(text) and text[j].isdigit(): j+=1
            run=text[i:j]
            if len(run)%2: toks.append(('B',run[0])); run=run[1:]; i+=1
            for k in range(0,len(run),2): toks.append(('C',run[k:k+2]))
            i=j
        else: toks.append(('B',text[i])); i+=1
    codes=[];cur=None
    for kind,v in toks:
        if kind=='F': 
            if cur is None: cur='C'; codes.append(105)
            codes.append(FNC1); continue
        if cur is None: cur=kind; codes.append(105 if kind=='C' else 104)
        elif cur!=kind: codes.append(99 if kind=='C' else 100); cur=kind
        codes.append(int(v) if kind=='C' else ord(v)-32)
    chk=(codes[0]+sum(i*c for i,c in enumerate(codes[1:],1)))%103
    return ''.join(P[c] for c in codes+[chk])+P[106]
if __name__=='__main__':
    import os,sys
    sys.path.insert(0,os.path.join(os.environ.get('IMB_REPO','../imb-reader-android'),'tools','emulator'))
    from scenes import PACKAGE_BARS
    for t in ['~420202600004~9205590123456712345670','420202600004~9205590123456712345670','~9205590123456712345670','9205590123456712345670']:
        print(t, encode(t)==PACKAGE_BARS)
