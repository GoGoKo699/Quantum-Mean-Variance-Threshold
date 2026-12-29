"""Direct sine-transform probability checks and dyadic cost test."""
from math import sin, cos, acos, pi
from cmath import exp

for d in (2,3,7,31):
    alpha=pi/(d+1)
    for a in (0,1e-5,.25,.7,1):
        theta=acos(1-2*a)
        law=[]
        for j in range(1,d+1):
            amp=sum(sin(r*alpha)*sin(r*j*alpha)*exp(1j*r*theta)
                    for r in range(1,d+1))*2/(d+1)
            law.append(((1-cos(j*alpha)/cos(alpha))/2,abs(amp)**2))
        assert abs(sum(p for z,p in law)-1)<1e-11
        assert abs(sum(p*z for z,p in law)-a)<1e-11
        expected=(d-1)/(d+1)*(sin(alpha)/cos(alpha))**2*a*(1-a)
        assert abs(sum(p*(z-a)**2 for z,p in law)-expected)<1e-11
for p in (1.2,4/3,1.6):
    series=[2**((2-1.5*p)*j) for j in range(20)]
    assert (series[-1]>1)==(p<4/3)
    assert (series[-1]<1)==(p>4/3)
    print("p",p,"dyadic sum",sum(series))
