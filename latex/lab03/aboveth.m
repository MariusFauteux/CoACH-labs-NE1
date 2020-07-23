function [Ids,Iohm1,Iohm2,Isat]=aboveth(Vg,Vs,Vd,VT0,beta,kappa)



Iohm1=beta/2/kappa*((kappa*(Vg-VT0)-Vs).^2-(kappa*(Vg-VT0)-Vd).^2);

cond=kappa*(Vg-VT0)>Vd;

Iohm2=beta*((Vg-VT0).*(Vd-Vs));

Isat=beta/2/kappa*((kappa*(Vg-VT0)-Vs).^2);

Ids=cond.*Iohm1-(cond-1).*Isat;