# Overview

During the laboratory exercises for the course Neuromorphic Engineering I, you will be working with the test chip Classchip2005Rev2008. 

A Python-based interface has been built to allow you to easily communicate with the chip through Jupyter Notebook on your own laptop. 

Each week you will have to complete the pre-lab, lab, and post-lab contained in a single notebook. 

In the notebook you will have to include both your answers to the theoretical questions (in Markdown cells) 
and the solutions (code, plots, analysis,...) to the exercises that require working with the chip.

---

# Installation

The interface requires to use Ubuntu 20.04. 

If you have Ubuntu on your laptop, you can install the interface using pip install
(?? @Carsten? details on pip installation)

`pip install ...`

For the students that have Windows or Mac on their laptop, we have set-up an Ubuntu-based virtual machine with the necessary libraries to communicate with the board. 

To import the existent virtual machine, Windows users should install VirtualBox. Mac users can either install VirtualBox or Parallels.

---

# Import the virtual machine on VirtualBox (for Windows and Mac users)

### Step 1. Dowload VirtualBox

You can download VirtualBox from the link: `https://www.virtualbox.org/wiki/Downloads`

Execute the .exe file and follow the steps. In the window "Would you like to install this device software" select Install.

Once the installation is complete, press Finish and launch the VirtualBox.


### Step 2. Download the NE-I virtual machine

You can download the necessary files for the NE-I virtual machine from the link: ???

Save the zip folder, extract the files and remember the location where you have extracted them. 



### Step 3. Import the NE-I virtual machine in VirtualBox

Once you launch VirtualBox, the window Oracle VM VirtualBox Manager should appear on your screen. 

In the menu at the top select File > Import Appliance 

On the Import Virtual Appliance wizard, click the browse icon button to choose the VM file you have downloaded in Step 2.

Then choose the hard disk location where you want the Virtual Machine to be saved and run, and then select Import.

Once the import is complete, you should see a new Virtual Machine named NE-I in the VirtualBox Manager window.

Select the NE-I machine and press Start. 

Once the virtual machine is running, you can log in with the following Username and Password.

`Username: ne-i`

`Password: ne2020`

---

# Import the virtual machine on Parallels (for Mac users)
?? @Elisa?