# utilties for labs

import dill
import pyplane
import logging

# https://stackoverflow.com/questions/6618795/get-locals-from-calling-namespace-in-python
import inspect

def get_caller_locals():
    frame = inspect.currentframe().f_back
    try:
        v = frame.f_locals
        return v
    finally:
        del frame


def printvars():
    from types import ModuleType
    tmp=None
    frame = inspect.currentframe().f_back
    try:
        tmp = frame.f_locals
    finally:
        del frame
    if tmp is None: return
    print('variables: ',end='')
    for k,v in tmp.items():
        if k.startswith('_') or k=='tmp' or k=='In' or k=='Out' or hasattr(v, '__call__') or isinstance(v,ModuleType):
            continue
        print(k, end=',')
    print('')

    
def savevars(filename=None):
    '''
    saves all local variables to a file with dill
    @param filename: the name of the file. If it is None then the variable names are printed
    '''
    import inspect,dill
    tmp=None
    frame = inspect.currentframe().f_back
    try:
        tmp = frame.f_locals
    finally:
        del frame
    if tmp is None: return

    data={}

    from types import ModuleType
    print('variables: ',end='')
    for k,v in tmp.items():
        # don't try to pickle any pyplane objects
        if k.startswith('_') or k=='tmp' or k=='In' or k=='Out' or hasattr(v, '__call__') \
            or isinstance(v,ModuleType): 
            continue
        if not dill.pickles(v):
            print('skipping non-pickleable {k}')
            continue
        print(k,end=',')
        data[k]=v
 
    if not filename is None:
    #    if not str(filename).endswith('.dil'): filename+='.dil'
       with open(filename,'wb') as f:
            try:
                dill.dump(data,f)
                print(f' are saved to {filename}')
            except TypeError as e:
                print(f'\n Error: {e}')

def loadvars(filename):
    """ Loads variables from file into the current workspace
    @param filename: the dill file to load from, e.g. lab1.dil
    """
    data=dill.load(filename)

import logging
# general logger. Produces nice output format with live hyperlinks for pycharm users
# to use it, just call log=get_logger() at the top of your python file
# all these loggers share the same logger name 'Control_Toolkit'

LOGGING_LEVEL = logging.DEBUG # usually INFO is good
class CustomFormatter(logging.Formatter):
    """Logging Formatter to add colors and count warning / errors"""
    # see https://stackoverflow.com/questions/384076/how-can-i-color-python-logging-output/7995762#7995762

    # \x1b[ (ESC[) is the CSI introductory sequence for ANSI https://en.wikipedia.org/wiki/ANSI_escape_code
    # The control sequence CSI n m, named Select Graphic Rendition (SGR), sets display attributes.
    grey = "\x1b[2;37m" # 2 faint, 37 gray
    yellow = "\x1b[33;21m"
    cyan = "\x1b[0;36m" # 0 normal 36 cyan
    green = "\x1b[31;21m" # dark green
    red = "\x1b[31;21m" # bold red
    bold_red = "\x1b[31;1m"
    light_blue = "\x1b[1;36m"
    blue = "\x1b[1;34m"
    reset = "\x1b[0m"
    # File "{file}", line {max(line, 1)}'.replace("\\", "/")
    format = '[%(levelname)s]: %(asctime)s - %(name)s - %(message)s (File "%(pathname)s", line %(lineno)d, in %(funcName)s)'

    FORMATS = {
        logging.DEBUG: grey + format + reset,
        logging.INFO: cyan + format + reset,
        logging.WARNING: red + format + reset,
        logging.ERROR: bold_red + format + reset,
        logging.CRITICAL: bold_red + format + reset
    }

    def format(self, record):
        log_fmt = self.FORMATS.get(record.levelno)
        formatter = logging.Formatter(log_fmt)
        return formatter.format(record).replace("\\", "/") #replace \ with / for pycharm links


def get_logger():
    """ Use get_logger to define a logger with useful color output and info and warning turned on according to the global LOGGING_LEVEL.

    :returns: the logger.
    """
    # logging.basicConfig(stream=sys.stdout, level=logging.INFO)
    logger = logging.getLogger('NE1') # tobi changed so all have same name so we can uniformly affect all of them
    logger.setLevel(LOGGING_LEVEL)
    # create console handler if this logger does not have handler yet
    if len(logger.handlers)==0:
        ch = logging.StreamHandler()
        ch.setFormatter(CustomFormatter())
        logger.addHandler(ch)
    return logger