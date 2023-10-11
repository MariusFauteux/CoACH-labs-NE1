#%% test Coach
# from ne1 import Coach

from ne1 import *
import logging

c=Coach(logging_level=logging.DEBUG)
# c.find_coach()
c.open()
c.close()

c.open()
c.setup_nfet()
c.set_nfet_vs(0)
c.set_nfet_vd(1)
import numpy as np
from engineering_notation import EngNumber as ef # format numbers in engineering format quickly, e.g. ef(2e-9)='2n'
for vgn in np.linspace(.4,.6,10):
    vgn_set=c.set_nfet_vg(vgn) # set gate voltage and get the quantized value
    idn=c.measure_nfet_id() # measure drain current
    isn=c.measure_nfet_is() # measure source current
    print(f'vgn={ef(vgn_set)}V: idn={ef(idn)}A isn={ef(isn)}A')
c.close() # release hooks, probably not needed

#%% test BiasGen
from ne1 import Coach
import pyplane
import logging

c=Coach(logging_level=logging.DEBUG)
# c.find_coach()
# c.open()
c.setup_nta()
print(type(pyplane.Coach.BiasAddress.NTA_VB_N))
c.set_bias(pyplane.Coach.BiasAddress.NDP_VB_N,
           pyplane.Coach.BiasType.N,
           pyplane.Coach.BiasGenMasterCurrent.I30nA,
           30)
c.set_nta_v1(.8)
c.set_nta_v2(.8)
c.measure_nta_vout()
# c.close()

# %%
c.close()
# %%
