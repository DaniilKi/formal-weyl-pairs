"""Independent ordinary-jet bound, by exact Schur reduction of the grade-19 equations."""
from flint import fmpq_mat, fmpq
from check_coefficient_correspondence import (T, DATA, SLOTS, ROWS, SQUARE_DEGREES,
                                             backgrounds, seeds, band, interpolate)

def take(M,rows,cols):
    return fmpq_mat([[M[i,j] for j in cols] for i in rows])

def pivots(M):
    N,rank=M.rref()
    result=[]
    for i in range(rank):
        start=1+result[-1] if result else 0
        result.append(next(j for j in range(start,N.ncols()) if N[i,j]))
    return result

def reduce_layer(jets):
    """Split off the constant invertible block. Its Schur complement has zero constant term."""
    M=jets[0]
    cols=pivots(M)
    rows=pivots(M.transpose())
    free_cols=sorted(set(range(M.ncols()))-set(cols))
    free_rows=sorted(set(range(M.nrows()))-set(rows))
    units=[take(j,rows,cols) for j in jets]
    below=[take(j,free_rows,cols) for j in jets]
    inverse=units[0].inv()
    quotient=[]
    residual=[]
    for d,j in enumerate(jets):
        b=take(j,rows,free_cols)
        for i in range(1,d+1): b-=units[i]*quotient[d-i]
        quotient.append(inverse*b)
        tail=take(j,free_rows,free_cols)
        for i in range(d+1): tail-=below[i]*quotient[d-i]
        residual.append(tail)
    assert not any(residual[0].entries())
    return residual[1:],len(cols)

def run(name,data):
    scalar=fmpq(-351 if name=="Consecutive" else -6831,56)
    bg=backgrounds(data,10,scalar)
    cap=19
    gaps=[DATA[a][0]-j for a,j in SLOTS]
    weights=[18-h for h in SQUARE_DEGREES]+[DATA[a][0]+DATA[b][0]-h for a,b,h in ROWS]
    cols=[(j,l) for j,g in enumerate(gaps) for l in range(cap-g+1)]
    rows=[(i,l) for i,w in enumerate(weights) for l in range(cap-w+1)]
    jets=[]
    for k in (0,5,10):
        vals=[band(bg,i,k,scalar) for i in range(19)]
        A=[[interpolate([m[i][j] for m in vals]) for j in range(9)] for i in range(len(vals[0]))]
        all_rows=[]
        for i,l in rows:
            polys=[(T+k)**l*q for q in A[i]]
            assert all(q.degree()<=cap-gaps[j] for j,q in enumerate(polys))
            all_rows.append([polys[j][level] for j,level in cols])
        jets.append(fmpq_mat(all_rows))
    assert (len(rows),len(cols))==(295,142)
    removed=[]
    while jets and 142-sum(removed)>10:
        jets,rank=reduce_layer(jets)
        removed.append(rank)
    assert removed == ([126,5,1] if name=="Consecutive" else [129,3])
    print(name,"rational pivot counts",removed,"cotangent dimension at most",142-sum(removed))

if __name__=="__main__":
    for name,data in seeds(): run(name,data)
