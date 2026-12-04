"""Check integrality of the early pivot system on the 208 repair family."""
from math import prod
from check_quartic_167_tangent import coefficients, rational
from check_quartic_183_intersection import quartic_baseline
from check_quartic_204_place import P,reconstruct
from check_quartic_joint_projection import eliminate
from check_quartic_prefix import response


def check():
    F,scalar,ev,base,_,_=quartic_baseline()
    early={(54,6),(57,6),(58,6),(61,6),(62,6),(63,7),(65,6),(67,7),(69,6),(73,6),(77,6)}
    coords=early|{(d,7) for d in range(71,120,4)}|{(d,6) for d in range(66,83,4)}
    keys,rows=response(F,scalar,ev,base,54,153,coords)
    keep={keys.index(k) for k in early}
    trace=[]
    solved,left=eliminate(rows,keep,trace)
    assert len(solved)==18 and len(solved)+len(keep)==len(keys)
    def residue(v):return sum(rational(q,P)*712**i for i,q in enumerate(coefficients(repr(v))))%P
    assert all(residue(slope) for _,_,slope in trace)
    _,_,full=reconstruct(208,True)
    vals={i:(full[d][j]-residue(base.get(d,{}).get(j,F(0))))%P for i,(d,j) in enumerate(keys) if i in keep}
    def value(poly):return sum(residue(c)*prod(vals[j] for j in mon) for mon,c in poly.items())%P
    for i,v in reversed(solved):vals[i]=value(v)
    assert all(value(p)==0 for p in left.values())
    for i,(d,j) in enumerate(keys):
        if d<=87:assert (vals[i]+residue(base.get(d,{}).get(j,F(0))))%P==full[d][j]
    # Check that the uniform multipliers used through 208 are all p-units.
    def a3(z):return (z+5)*(z+6)*(3*z+92)
    def a5(z):return (z+8)*(z+9)*(z+10)*(z+11)*(z+39)
    assert all(a3(z)%P for z in range(22)) and all(a5(z)%P for z in range(14))
    C25=F("6690623296555973/22090226380215*a^3 - 47463793772867494/22090226380215*a^2 + 54956422894933541/22090226380215*a + 7421864347726632/1472681758681")
    C26=F("-124794669314022279/14726817586810*a^3 + 442651468012177281/7363408793405*a^2 - 1025056757475064743/14726817586810*a - 207650856859221204/1472681758681")
    assert residue(C25) and residue(C26)
    print('verified 18 early unit pivots and all subsequent low-row unit multipliers',flush=True)


if __name__=='__main__':check()
