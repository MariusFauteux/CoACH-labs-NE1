# Table of Contents

* [..ne1](#..ne1)
  * [CustomFormatter](#..ne1.CustomFormatter)
    * [grey](#..ne1.CustomFormatter.grey)
    * [cyan](#..ne1.CustomFormatter.cyan)
    * [green](#..ne1.CustomFormatter.green)
    * [red](#..ne1.CustomFormatter.red)
  * [get\_logger](#..ne1.get_logger)
  * [Coach](#..ne1.Coach)
    * [DEFAULT\_USB\_PORT](#..ne1.Coach.DEFAULT_USB_PORT)
    * [\_\_init\_\_](#..ne1.Coach.__init__)
    * [\_\_del\_\_](#..ne1.Coach.__del__)
    * [open](#..ne1.Coach.open)
    * [find\_coach](#..ne1.Coach.find_coach)
    * [is\_open](#..ne1.Coach.is_open)
    * [close](#..ne1.Coach.close)
    * [check\_open](#..ne1.Coach.check_open)
    * [get\_firmware\_version](#..ne1.Coach.get_firmware_version)
    * [get\_pyplane](#..ne1.Coach.get_pyplane)
    * [read\_events](#..ne1.Coach.read_events)
    * [reset\_soft](#..ne1.Coach.reset_soft)
    * [reset\_hard](#..ne1.Coach.reset_hard)
    * [setup\_nfet](#..ne1.Coach.setup_nfet)
    * [set\_nfet\_vg](#..ne1.Coach.set_nfet_vg)
    * [set\_nfet\_vb](#..ne1.Coach.set_nfet_vb)
    * [set\_nfet\_vs](#..ne1.Coach.set_nfet_vs)
    * [set\_nfet\_vd](#..ne1.Coach.set_nfet_vd)
    * [measure\_nfet\_id](#..ne1.Coach.measure_nfet_id)
    * [measure\_nfet\_is](#..ne1.Coach.measure_nfet_is)
    * [NFA\_LENGTHS\_UNIT\_UM](#..ne1.Coach.NFA_LENGTHS_UNIT_UM)
    * [setup\_nfa](#..ne1.Coach.setup_nfa)
    * [set\_nfa\_vg](#..ne1.Coach.set_nfa_vg)
    * [setup\_pfa](#..ne1.Coach.setup_pfa)
    * [set\_pfa\_vg](#..ne1.Coach.set_pfa_vg)
    * [setup\_pfet](#..ne1.Coach.setup_pfet)
    * [set\_pfet\_vg](#..ne1.Coach.set_pfet_vg)
    * [set\_pfet\_vb](#..ne1.Coach.set_pfet_vb)
    * [set\_pfet\_vs](#..ne1.Coach.set_pfet_vs)
    * [set\_pfet\_vd](#..ne1.Coach.set_pfet_vd)
    * [measure\_pfet\_id](#..ne1.Coach.measure_pfet_id)
    * [measure\_pfet\_is](#..ne1.Coach.measure_pfet_is)
    * [setup\_diffpair\_n](#..ne1.Coach.setup_diffpair_n)
    * [set\_diffpair\_n\_v1](#..ne1.Coach.set_diffpair_n_v1)
    * [set\_diffpair\_n\_v2](#..ne1.Coach.set_diffpair_n_v2)
    * [set\_diffpair\_n\_ib](#..ne1.Coach.set_diffpair_n_ib)
    * [setup\_dpn](#..ne1.Coach.setup_dpn)
    * [set\_dpn\_v1](#..ne1.Coach.set_dpn_v1)
    * [set\_dpn\_v2](#..ne1.Coach.set_dpn_v2)
    * [set\_dpn\_ib](#..ne1.Coach.set_dpn_ib)
    * [set\_bab\_ib](#..ne1.Coach.set_bab_ib)
    * [NTA\_I1\_C2F\_CHANNEL](#..ne1.Coach.NTA_I1_C2F_CHANNEL)
    * [NTA\_I2\_C2F\_CHANNEL](#..ne1.Coach.NTA_I2_C2F_CHANNEL)
    * [NTA\_VOUT\_ADC\_CHANNEL](#..ne1.Coach.NTA_VOUT_ADC_CHANNEL)
    * [setup\_nta](#..ne1.Coach.setup_nta)
    * [set\_nta\_ib](#..ne1.Coach.set_nta_ib)
    * [set\_nta\_v1](#..ne1.Coach.set_nta_v1)
    * [set\_nta\_v2](#..ne1.Coach.set_nta_v2)
    * [PTA\_I1\_C2F\_CHANNEL](#..ne1.Coach.PTA_I1_C2F_CHANNEL)
    * [PTA\_I2\_C2F\_CHANNEL](#..ne1.Coach.PTA_I2_C2F_CHANNEL)
    * [PTA\_VOUT\_ADC\_CHANNEL](#..ne1.Coach.PTA_VOUT_ADC_CHANNEL)
    * [setup\_pta](#..ne1.Coach.setup_pta)
    * [set\_pta\_ib](#..ne1.Coach.set_pta_ib)
    * [set\_pta\_v1](#..ne1.Coach.set_pta_v1)
    * [set\_pta\_v2](#..ne1.Coach.set_pta_v2)
    * [WRT\_VOUT\_ADC\_CHANNEL](#..ne1.Coach.WRT_VOUT_ADC_CHANNEL)
    * [setup\_wrt](#..ne1.Coach.setup_wrt)
    * [set\_wrt\_ib](#..ne1.Coach.set_wrt_ib)
    * [set\_wrt\_v1](#..ne1.Coach.set_wrt_v1)
    * [set\_wrt\_v2](#..ne1.Coach.set_wrt_v2)
    * [measure\_wrt\_vout](#..ne1.Coach.measure_wrt_vout)
    * [measure\_c2f\_freqs](#..ne1.Coach.measure_c2f_freqs)
    * [set\_bias](#..ne1.Coach.set_bias)
  * [input\_with\_timeout](#..ne1.input_with_timeout)
  * [yes\_or\_no\_or\_always](#..ne1.yes_or_no_or_always)
* [..ne1\_test](#..ne1_test)

<a id="..ne1"></a>

# ..ne1

<a id="..ne1.CustomFormatter"></a>

## CustomFormatter Objects

```python
class CustomFormatter(logging.Formatter)
```

Logging Formatter to add colors and count warning / errors

<a id="..ne1.CustomFormatter.grey"></a>

#### grey

2 faint, 37 gray

<a id="..ne1.CustomFormatter.cyan"></a>

#### cyan

0 normal 36 cyan

<a id="..ne1.CustomFormatter.green"></a>

#### green

dark green

<a id="..ne1.CustomFormatter.red"></a>

#### red

bold red

<a id="..ne1.get_logger"></a>

#### get\_logger

```python
def get_logger()
```

Use get_logger to define a logger with useful color output and info and warning turned on according to the global LOGGING_LEVEL.

**Returns**:

the logger.

<a id="..ne1.Coach"></a>

## Coach Objects

```python
class Coach()
```

A wrapper for pyplane to make it easier to use in python notebooks.

The main methods are open(), close(), and setup_XXX() methods. These setup experiments and simplify the measurements.

There are also methods for setting up measuring the C2F output frequencies and for setting biases.

<a id="..ne1.Coach.DEFAULT_USB_PORT"></a>

#### DEFAULT\_USB\_PORT

the default USB port that Teensy appears on https://rfc1149.net/blog/2013/03/05/what-is-the-difference-between-devttyusbx-and-devttyacmx/

<a id="..ne1.Coach.__init__"></a>

#### \_\_init\_\_

```python
def __init__(logging_level=_LOGGING_LEVEL)
```

Make a new CoACH device. Coach() is a wrapper for pyplane to make it easier to use in python notebooks.

The main methods are open(), close(), and setup_XXX() methods. These setup experiments and simplify the measurements.

    There are also methods for setting up measuring the C2F output frequencies and for setting biases.

**Arguments**:

- `logging_level`: set the logging level, e.g. logging.DEBUG. Default is logging.INFO

<a id="..ne1.Coach.__del__"></a>

#### \_\_del\_\_

```python
def __del__()
```

We override the default destructor to make sure the Pyplane object is deleted

<a id="..ne1.Coach.open"></a>

#### open

```python
def open(usbport: str = None)
```

Opens the CoACH Plane PCB

**Arguments**:

- `usbport`: the name of the Teensy USB port, if None, then try to scan for Teensyduino

<a id="..ne1.Coach.find_coach"></a>

#### find\_coach

```python
def find_coach()
```

Finds the CoACH board USB device if it is there.

**Returns**:

the device name, e.g. /dev/ttyACM0, or None if it is not found

<a id="..ne1.Coach.is_open"></a>

#### is\_open

```python
def is_open()
```

check if board is open

**Returns**:

True if open and firmware version is not error timeout value

<a id="..ne1.Coach.close"></a>

#### close

```python
def close()
```

Closes the board. Deletes the pyplane.Plane() object.

<a id="..ne1.Coach.check_open"></a>

#### check\_open

```python
def check_open()
```

Checks if open and opens if not.

<a id="..ne1.Coach.get_firmware_version"></a>

#### get\_firmware\_version

```python
def get_firmware_version()
```

returns the firmware version

**Returns**:

a 3-tuple, e.g. (1,24,12)

<a id="..ne1.Coach.get_pyplane"></a>

#### get\_pyplane

```python
def get_pyplane()
```

Returns the low level pyplane object

<a id="..ne1.Coach.read_events"></a>

#### read\_events

```python
def read_events()
```

read any events sitting on CoACH output buffer

**Returns**:

a list of events

<a id="..ne1.Coach.reset_soft"></a>

#### reset\_soft

```python
def reset_soft()
```

do a soft reset

<a id="..ne1.Coach.reset_hard"></a>

#### reset\_hard

```python
def reset_hard()
```

do a hard reset

<a id="..ne1.Coach.setup_nfet"></a>

#### setup\_nfet

```python
def setup_nfet()
```

Setup the nfet for measurement

<a id="..ne1.Coach.set_nfet_vg"></a>

#### set\_nfet\_vg

```python
def set_nfet_vg(v)
```

set the nfet gate voltage

**Returns**:

the actual voltage set after DAC quantization

<a id="..ne1.Coach.set_nfet_vb"></a>

#### set\_nfet\_vb

```python
def set_nfet_vb(v)
```

does nothing, since nfet bulk is always zero

<a id="..ne1.Coach.set_nfet_vs"></a>

#### set\_nfet\_vs

```python
def set_nfet_vs(v)
```

set the nfet source voltage

<a id="..ne1.Coach.set_nfet_vd"></a>

#### set\_nfet\_vd

```python
def set_nfet_vd(v)
```

set the nfet drain voltage

<a id="..ne1.Coach.measure_nfet_id"></a>

#### measure\_nfet\_id

```python
def measure_nfet_id()
```

measure the nfet drain current and return it

**Returns**:

the current in amps

<a id="..ne1.Coach.measure_nfet_is"></a>

#### measure\_nfet\_is

```python
def measure_nfet_is()
```

measure the nfet source current and return it

**Returns**:

the current in amps

<a id="..ne1.Coach.NFA_LENGTHS_UNIT_UM"></a>

#### NFA\_LENGTHS\_UNIT\_UM

the length in um of the NFETs in the NFA are (N+1)*NFA_LENGTHS_UNIT_UM where N is the C2F channel number

<a id="..ne1.Coach.setup_nfa"></a>

#### setup\_nfa

```python
def setup_nfa()
```

Sets up the NFET array.

Set the common gate voltages with `set_nfa_vg()` and read
the drain currents with `measure_c2f_freqs()`. 

The 16 C2F channels are the 16 FETs.

The FET lengths are  in `(N+1)*NFA_LENGTHS_UNIT_UM` where `N` is the C2F channel number.

<a id="..ne1.Coach.set_nfa_vg"></a>

#### set\_nfa\_vg

```python
def set_nfa_vg(vgn)
```

Sets the NFET array gate voltage

**Arguments**:

- `vgn`: the gate voltage

**Returns**:

the quantized voltage

<a id="..ne1.Coach.setup_pfa"></a>

#### setup\_pfa

```python
def setup_pfa()
```

Sets up the PFET array.

Set the common gate voltages with `set_nfa_vg()` and read
the drain currents with `measure_c2f_freqs()`. 

The 16 C2F channels are the 16 FETs.

The FET lengths are  in `(N+1)*NFA_LENGTHS_UNIT_UM` where `N` is the C2F channel number.

<a id="..ne1.Coach.set_pfa_vg"></a>

#### set\_pfa\_vg

```python
def set_pfa_vg(vgp)
```

Sets the PFET array gate voltage

**Arguments**:

- `vgp`: the gate voltage

**Returns**:

the quantized voltage

<a id="..ne1.Coach.setup_pfet"></a>

#### setup\_pfet

```python
def setup_pfet()
```

setup the PFET for measurement

<a id="..ne1.Coach.set_pfet_vg"></a>

#### set\_pfet\_vg

```python
def set_pfet_vg(v)
```

set the pfet gate voltage

**Returns**:

the actual voltage set after DAC quantization

<a id="..ne1.Coach.set_pfet_vb"></a>

#### set\_pfet\_vb

```python
def set_pfet_vb(v)
```

set the pfet bulk voltage

<a id="..ne1.Coach.set_pfet_vs"></a>

#### set\_pfet\_vs

```python
def set_pfet_vs(v)
```

set the pfet source voltage

<a id="..ne1.Coach.set_pfet_vd"></a>

#### set\_pfet\_vd

```python
def set_pfet_vd(v)
```

set the pfet drain voltage

<a id="..ne1.Coach.measure_pfet_id"></a>

#### measure\_pfet\_id

```python
def measure_pfet_id()
```

measure the pfet source current and return it

**Returns**:

the current in amps

<a id="..ne1.Coach.measure_pfet_is"></a>

#### measure\_pfet\_is

```python
def measure_pfet_is()
```

measure the pfet source current and return it

**Returns**:

the current in amps

<a id="..ne1.Coach.setup_diffpair_n"></a>

#### setup\_diffpair\_n

```python
@deprecated('Use setup_dpn() instead')
def setup_diffpair_n()
```

Sets up n-type diff pair

<a id="..ne1.Coach.set_diffpair_n_v1"></a>

#### set\_diffpair\_n\_v1

```python
@deprecated('Use set_dpn_v1() instead')
def set_diffpair_n_v1(v1)
```

Sets NDP V1

**Arguments**:

- `v1`: the voltage

**Returns**:

its quantized value

<a id="..ne1.Coach.set_diffpair_n_v2"></a>

#### set\_diffpair\_n\_v2

```python
@deprecated('Use set_dpn_v2() instead')
def set_diffpair_n_v2(v2: float)
```

Sets NDP V2

**Arguments**:

- `v2`: the voltage

**Returns**:

its quantized value

<a id="..ne1.Coach.set_diffpair_n_ib"></a>

#### set\_diffpair\_n\_ib

```python
@deprecated('Use set_dpn_ib() instead')
def set_diffpair_n_ib(bias_coarse: pyplane.Coach.BiasGenMasterCurrent,
                      fine_value)
```

Sets the bias current of the NDP (n type diff pair).

<a id="..ne1.Coach.setup_dpn"></a>

#### setup\_dpn

```python
def setup_dpn()
```

Sets up n-type diff pair.

<a id="..ne1.Coach.set_dpn_v1"></a>

#### set\_dpn\_v1

```python
def set_dpn_v1(v1)
```

Sets NDP V1

**Arguments**:

- `v1`: the voltage

**Returns**:

its quantized value

<a id="..ne1.Coach.set_dpn_v2"></a>

#### set\_dpn\_v2

```python
def set_dpn_v2(v2)
```

Sets NDP V2

**Arguments**:

- `v2`: the voltage

**Returns**:

its quantized value

<a id="..ne1.Coach.set_dpn_ib"></a>

#### set\_dpn\_ib

```python
def set_dpn_ib(bias_coarse: pyplane.Coach.BiasGenMasterCurrent, fine_value)
```

Sets the bias current of the NDP (n type diff pair).

**Arguments**:

- `bias_coarse`: A coarse value of current.
allowed values are I60pA, I460pA, I3_8nA, I30nA, I240nA. 
See [coach.h](https://code.ini.uzh.ch/CoACH/CoACH_Teensy_interface/-/blob/master/src/pc/coach.h);
- `fine_value`: 0-255 int fine value. 
0 should not really be used since the current is badly defined.

<a id="..ne1.Coach.set_bab_ib"></a>

#### set\_bab\_ib

```python
def set_bab_ib(coarse_current_bab: pyplane.Coach.BiasGenMasterCurrent,
               fine_current_bab)
```

Sets the bias current of the BAB bump-antibump circuit.

**Arguments**:

- `bias_coarse`: A coarse value of current.
allowed values are I60pA, I460pA, I3_8nA, I30nA, I240nA. 
See [coach.h](https://code.ini.uzh.ch/CoACH/CoACH_Teensy_interface/-/blob/master/src/pc/coach.h);
- `fine_value`: 0-255 int fine value. 
0 should not really be used since the current is badly defined.

**Returns**:

the bias current.
This function accounts for the W/L ratio of BAB bias FET.

<a id="..ne1.Coach.NTA_I1_C2F_CHANNEL"></a>

#### NTA\_I1\_C2F\_CHANNEL

Iplus channel for NTA with output clamped to 1V

<a id="..ne1.Coach.NTA_I2_C2F_CHANNEL"></a>

#### NTA\_I2\_C2F\_CHANNEL

Iminus channel for NTA with output clamped to 1V

<a id="..ne1.Coach.NTA_VOUT_ADC_CHANNEL"></a>

#### NTA\_VOUT\_ADC\_CHANNEL

the Vout ADC channel for the 3d NTA that is open-circuited

<a id="..ne1.Coach.setup_nta"></a>

#### setup\_nta

```python
def setup_nta()
```

Sets up the NTA (n-type 5-T transamp).

<a id="..ne1.Coach.set_nta_ib"></a>

#### set\_nta\_ib

```python
def set_nta_ib(bias_coarse: pyplane.Coach.BiasGenMasterCurrent,
               fine_value: int)
```

Sets the bias current of the NTA.

**Arguments**:

- `bias_coarse`: A coarse value of current.
allowed values are I60pA, I460pA, I3_8nA, I30nA, I240nA. 
See [coach.h](https://code.ini.uzh.ch/CoACH/CoACH_Teensy_interface/-/blob/master/src/pc/coach.h);
- `fine_value`: 0-255 int fine value. 
0 should not really be used since the current is badly defined.

**Returns**:

the bias current.

<a id="..ne1.Coach.set_nta_v1"></a>

#### set\_nta\_v1

```python
def set_nta_v1(v1)
```

Sets NTA V1 input

**Arguments**:

- `v1`: volts

<a id="..ne1.Coach.set_nta_v2"></a>

#### set\_nta\_v2

```python
def set_nta_v2(v2)
```

Sets NTA V2 input

**Arguments**:

- `v2`: volts

<a id="..ne1.Coach.PTA_I1_C2F_CHANNEL"></a>

#### PTA\_I1\_C2F\_CHANNEL

Iplus channel for PTA with output clamped to 1V

<a id="..ne1.Coach.PTA_I2_C2F_CHANNEL"></a>

#### PTA\_I2\_C2F\_CHANNEL

Iminus channel for PTA with output clamped to 1V

<a id="..ne1.Coach.PTA_VOUT_ADC_CHANNEL"></a>

#### PTA\_VOUT\_ADC\_CHANNEL

the Vout ADC channel for the 3d PTA that is open-circuited

<a id="..ne1.Coach.setup_pta"></a>

#### setup\_pta

```python
def setup_pta()
```

Sets up the PTA (p-type 5-T transamp).

<a id="..ne1.Coach.set_pta_ib"></a>

#### set\_pta\_ib

```python
def set_pta_ib(bias_coarse: pyplane.Coach.BiasGenMasterCurrent, fine_value)
```

Sets the bias current of the PTA.

**Arguments**:

- `bias_coarse`: A coarse value of current.
allowed values are I60pA, I460pA, I3_8nA, I30nA, I240nA. 
See [coach.h](https://code.ini.uzh.ch/CoACH/CoACH_Teensy_interface/-/blob/master/src/pc/coach.h);
- `fine_value`: 0-255 int fine value. 
0 should not really be used since the current is badly defined.

**Returns**:

the bias current.

<a id="..ne1.Coach.set_pta_v1"></a>

#### set\_pta\_v1

```python
def set_pta_v1(v1)
```

Sets PTA V1 input

**Arguments**:

- `v1`: volts

<a id="..ne1.Coach.set_pta_v2"></a>

#### set\_pta\_v2

```python
def set_pta_v2(v2)
```

Sets PTA V2 input

**Arguments**:

- `v2`: volts

<a id="..ne1.Coach.WRT_VOUT_ADC_CHANNEL"></a>

#### WRT\_VOUT\_ADC\_CHANNEL

the Vout ADC channel for the 3d PTA that is open-circuited

<a id="..ne1.Coach.setup_wrt"></a>

#### setup\_wrt

```python
def setup_wrt()
```

Sets up the WRT (wide output range transamp). Note only the Vout node can be measured in open loop.

<a id="..ne1.Coach.set_wrt_ib"></a>

#### set\_wrt\_ib

```python
def set_wrt_ib(bias_coarse: pyplane.Coach.BiasGenMasterCurrent, fine_value)
```

Sets the bias current of the WRT.

**Arguments**:

- `bias_coarse`: A coarse value of current.
allowed values are I60pA, I460pA, I3_8nA, I30nA, I240nA. 
See [coach.h](https://code.ini.uzh.ch/CoACH/CoACH_Teensy_interface/-/blob/master/src/pc/coach.h);
- `fine_value`: 0-255 int fine value. 
0 should not really be used since the current is badly defined.

<a id="..ne1.Coach.set_wrt_v1"></a>

#### set\_wrt\_v1

```python
def set_wrt_v1(v1)
```

Sets PTA V1 input

**Arguments**:

- `v1`: volts

<a id="..ne1.Coach.set_wrt_v2"></a>

#### set\_wrt\_v2

```python
def set_wrt_v2(v2)
```

Sets PTA V2 input

**Arguments**:

- `v2`: volts

<a id="..ne1.Coach.measure_wrt_vout"></a>

#### measure\_wrt\_vout

```python
def measure_wrt_vout()
```

Returns the WRT output voltage.

<a id="..ne1.Coach.measure_c2f_freqs"></a>

#### measure\_c2f\_freqs

```python
def measure_c2f_freqs(duration=0.1)
```

Measures all the C2F frequencies and returns the array of measurements.

**Arguments**:

- `duration`: how long to measure event rate for in seconds

**Returns**:

16 C2F frequencies in Hz

<a id="..ne1.Coach.set_bias"></a>

#### set\_bias

```python
def set_bias(bias_address: pyplane.Coach.BiasAddress,
             bias_type: pyplane.Coach.BiasType,
             coarse_current: pyplane.Coach.BiasGenMasterCurrent,
             fine_value: int)
```

Set a particular bias. To use this class, import the pyplane class to access its constants. E.g.

```
        import pyplane
        from ne1 import Coach
        c=Coach()
        c.open
        c.set_bias(pyplane.Coach.BiasAddress.NDP_VB_N,
            pyplane.Coach.BiasType.N,
            pyplane.Coach.BiasGenMasterCurrent.I30nA,
            30)
```

**Arguments**:

- `bias_address`: the particular bias, 
one of pyplane.Coach.BiasAddress, e.g. pyplane.Coach.BiasAddress.NDP_VB_N; see [BiasAddress in coach.h](https://code.ini.uzh.ch/CoACH/CoACH_Teensy_interface/-/blob/master/src/pc/coach.h).
See also Section 6.3/Table 7 of [Coach chip design report](https://drive.google.com/file/d/1ljX2ACBuOxAENr4ZQkguyslIfM6LT5ks/view?usp=sharing).
- `bias_type`: the type of bias (N or P), 
see :py:class: typically pyplane.Coach.BiasType.N or pyplane.Coach.BiasType.P see [BiasType in coach.h](https://code.ini.uzh.ch/CoACH/CoACH_Teensy_interface/-/blob/master/src/pc/coach.h)
- `coarse_current`: one of pyplane.Coach.BiasGenMasterCurrent, e.g. pyplane.Coach.BiasGenMasterCurrent.I30nA; 
allowed values are I60pA, I460pA, I3_8nA, I30nA, I240nA. 
See [coach.h](https://code.ini.uzh.ch/CoACH/CoACH_Teensy_interface/-/blob/master/src/pc/coach.h);
- `fine_value`: 0-255 int fine value. 
0 should not really be used since the current is badly defined.

**Returns**:

the computed actual current in Amps as COARSE_CURRENTS[coarse_current]*fine_current/255

<a id="..ne1.input_with_timeout"></a>

#### input\_with\_timeout

```python
def input_with_timeout(prompt, timeout=30)
```

get input with timeout

**Arguments**:

- `prompt`: the prompt to print
- `timeout`: timeout in seconds, or None to disable

**Raises**:

- `None`: TimeoutError if times out

**Returns**:

the input

<a id="..ne1.yes_or_no_or_always"></a>

#### yes\_or\_no\_or\_always

```python
def yes_or_no_or_always(question, default='y', timeout=None)
```

Get Yes/No/Always answer with default choice and optional timeout

**Arguments**:

- `question`: prompt
- `default`: the default choice, i.e. 'y' or 'n' or 'a'
- `timeout`: the timeout in seconds, default is None

**Returns**:

'yes' or 'no' or 'always'

<a id="..ne1_test"></a>

# ..ne1\_test

