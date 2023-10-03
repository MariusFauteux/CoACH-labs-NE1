from ne1 import savevars,loadvars
from ne1 import Coach
import numpy as np
a=1
b=[2,3]
c='string'
d=np.array([1,2,3])
o=(i for i in []) # make generator that cannot be pickled
print([a,b,c,o])
savevars('testvars')
del b,c
loadvars('testvars',overwrite='no')
loadvars('testvars',overwrite='yes')
del a,b
loadvars('testvars',overwrite='prompt')

print(a)
print(b)
print(c)


# from ne1 import *
# c=Coach()
# c.open()
# c.setup_nfet()
# c.set_nfet_vs(0)
# c.set_nfet_vd(1)
# import numpy as np
# from engineering_notation import EngNumber as ef # format numbers in engineering format quickly, e.g. ef(2e-9)='2n'
# for vgn in np.linspace(.4,.6,10):
#     vgn_set=c.set_nfet_vg(vgn) # set gate voltage and get the quantized value
#     idn=c.measure_nfet_id() # measure drain current
#     isn=c.measure_nfet_is() # measure source current
#     print(f'vgn={ef(vgn_set)}V: idn={ef(idn)}A isn={ef(isn)}A')
# c.close() # release hooks, probably not needed