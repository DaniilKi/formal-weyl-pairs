"""Count the rows, shifts and determinant degrees for the full 130-layer response window."""
from collections import Counter
from check_quartic_origin_continuation import correction_matrix

def verify():
    first = 269
    offsets = range(-68,131)
    pivots = [len(correction_matrix(first+r,lambda c:c)[4]) for r in offsets]
    assert Counter(pivots)=={6:150,7:49}
    columns25 = [s for s in offsets if (first+s)%4==3 and s+34<=130]
    columns26 = [s for s in offsets if (first+s)%4==2 and s+68<=130]
    assert len(columns25)==41 and len(columns26)==33
    assert all(s+5+4*i in columns25 for s in columns26 for i in range(8))
    dimension = sum(pivots)+len(columns25)+len(columns26)
    shift = 34*len(columns25)+68*len(columns26)
    den_degree = 6*len(offsets)+3*len(columns25)+5*len(columns26)
    bounds = {h: dimension+1+(shift+h)//7 for h in range(2,131,4)}
    assert (dimension,shift,den_degree,bounds[130])==(1317,3638,1482,1856)
    print("matrix dimension",dimension,"denominator degree",den_degree,
          "maximum numerator degree",max(bounds.values()))

if __name__=='__main__':
    verify()
