# intended for either running from command line or testing with pytest
# pip install pytest
# Either
# from root of CoACH-labs, do "pytest"
# or use vscode testing facility to show you all these tests that you can run one by one

from ne1 import Coach # import Coach() class
import logging
import pyplane
from deprecated import deprecated
import pytest
import time
from matplotlib import pyplot as plt
import numpy as np
from tqdm import tqdm

@pytest.mark.serial  #https://github.com/pytest-dev/pytest-xdist/issues/84
def test_open_close():
    p=Coach(logging_level=logging.DEBUG) # NOTE change to INFO to reduce clutter - create a Coach object called p; you will use it to talk to class chip, change to logging.DEBUG for troubleshooting
    p.open()
    p.close()

@pytest.mark.serial
def test_dac_and_current_adc():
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

@pytest.mark.serial
def test_nta():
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

@pytest.mark.serial
def test_dvs():
    p=Coach(logging_level=logging.DEBUG)
    try:
        p.open()
        p.reset_soft()
        p.setup_dvs()
        e=p.capture_events(2) # max is 64 (64k ms)
        print(f'events returned: {e}')
        assert len(e)>0, 'DVS did not return any events'
    finally:
        p.close()

@pytest.mark.serial
def test_ahn(): # axon hillock test
    ### NOTE you must be running a DISPLAY (e.g. Xserver) for the pyplot window to show

    p=Coach(logging_level=logging.DEBUG)
    try:
        p.open()
        p.reset_soft()
        p.disable_all_aer_event_sources()
        p.setup_ahn()
        t=5
        dt=.01
        # e=p.capture_events(5) # max is 64 (64k ms) # should make about 2-3 spikes
        p.request_events(t)
        ts=np.arange(0,t,dt)
        vms=[]
        for t in tqdm(ts):
            vms.append(p.read_ahn_vout())
            time.sleep(dt)
        vms=np.array(vms)
        es=p.read_events()
        print(f'Number of events returned: {es}')
        print('Timestamp\t\tAddress')
        timestamps=[]
        addresses=[]
        for e in es:
            print(f'{e.timestamp}\t\t{e.address}')
            timestamps.append(e.timestamp)
            addresses.append(e.address)
        plt.subplot(2,1,1)
        plt.plot(ts,vms)
        plt.xlabel('time (s)')
        plt.ylabel('Vmem (V)')
        plt.subplot(2,1,2)
        plt.plot(timestamps,addresses,'x')
        plt.xlabel('time (s)')
        plt.ylabel('address')
        plt.show()
        assert len(es)>0, 'AHN (axon hillock) did not return any events'
    finally:
        p.close()

def test_plt():
    ### NOTE you must be running a DISPLAY (e.g. Xserver) for the pyplot window to show
    # and you must close the plot for test to continue
    from matplotlib import pyplot as plt
    import numpy as np
    x=np.linspace(0,1,100)
    y=x
    plt.plot(x,y)
    plt.show()    

if __name__=='__main__':
    test_open_close()