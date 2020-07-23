function [Ids,Ibs,Ias]=belowth(Vg,Vs,Vd,UT,kappa)



Ids=I0*exp(kappa*Vg/UT).*(exp(-Vs/UT)-exp(-Vd/UT))
