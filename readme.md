# Overview

During the laboratory exercises for the course Neuromorphic Engineering I (*NE1*), you will be working with the CoACH chip. 

A Python-based interface has been built to allow you to communicate with the chip through Python scripts or Python Jupyter Notebooks on your own laptop. 

Each week you will have to complete the pre-lab, lab, and post-lab contained in a single notebook. 

In the notebook you will have to include both your answers to the theoretical questions (in Markdown cells) 
and the solutions (code, plots, analysis,...) to the exercises that require working with the chip.

Afte you complete the lab, each student should upload an individual copy of the notebook named with the students name (e.g. Lab1_Setup_GroupXX_Marilyn_Monroe.pynb) to the course dropbox for the week's exercise. If your TA has given you a group number then use it for the XX.

---

# Installation

The interface requires to use Ubuntu 20.04 later, or some other linux where the Python extension module, pyplane, can be built.

Windows 11 users can use WSL2 Ubuntu 20 virtual machine (VM) and map the USB serial port through to this VM.

Mac users with ARM processor (M1) must compile pyplane by cloning from https://code.ini.uzh.ch/CoACH/CoACH_Teensy_interface and building locally.
Refer to the readme.md file there.

If you have Ubuntu 20.04 or later and Python 3.6, 3.7, 3.8 or 3.9 on your laptop, you can install the interface using pip install:

`pip install pyplane`

If you get the error that there is no supported version, then it is likely you are not using one of the versions of Python listed above.
Check your Python version with `python --version`.

Users with Python 3.10 or later can either install and use an earlier version of Python,
or take the same approach as Mac users with ARM processor as described above.

For the students that have Windows or Mac on their laptop, we have set-up an Ubuntu-based virtual machine with the necessary libraries to communicate with the board. 

---

# Import the virtual machine on VirtualBox (for Windows and Mac users)

### Step 1. Dowload VirtualBox

You can download VirtualBox from the link: `https://www.virtualbox.org/wiki/Downloads`

Execute the .exe file and follow the steps. In the window "Would you like to install this device software" select Install.

Once the installation is complete, press Finish and launch the VirtualBox.


### Step 2. Download the NE1 virtual machine

You can download the necessary files for the NE-I virtual machine from the link: https://drive.google.com/drive/folders/1EkAQKl0EJHRgRVkyJFT04wVFNGLAdWZY?usp=sharing

Save the .ova somewhere. It is a big file >7GB. 



### Step 3. Import the NE1 virtual machine in VirtualBox

Once you launch VirtualBox, the window Oracle VM VirtualBox Manager should appear on your screen. 

In the menu at the top select File > Import Appliance 

On the Import Virtual Appliance wizard, click the browse icon button to choose the VM file you have downloaded in Step 2.

Then choose the hard disk location where you want the Virtual Machine to be saved and run, and then select Import.

Once the import is complete, you should see a new Virtual Machine named "Ubuntu 20 NE1 coach chip labs" in the VirtualBox Manager window.

Select the NE1 machine and press Start. 

Once the virtual machine is running, you can log in with the following Username and Password.

`Username: ne1`

`Password: ne1`

This Ubuntu 20 machine has Python 3.8 with all the necessary libraries, code (vscode, for people who prefer to work with notebooks this way) and various other useful utilities.

# Getting latest updated exercises

From a terminal
```
git clone https://code.ini.uzh.ch/CoACH/CoACH-labs
```

Updating labs
```
cd CoACH-labs
git pull
```


# Starting notebook

From a terminal after you cd to the CoACH-labs directory, you should be able to start an exercise notebook with

`jupyter <notebook_name.ipynb`

