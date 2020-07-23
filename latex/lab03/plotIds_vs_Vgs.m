function []=plotIds_vs_Vds()

W=32e-6;
L=32e-6;
VT0=0.8;
mu=1450e-4;
epsilon=1.04e-10;
t=400e-10;
C=epsilon/t;
beta=mu*C*W/L;
kappa=0.9;
Vs=0;
Vd=2;
Vg=VT0:0.1:5;

figure(1);
clf;

[Ids,Iohm1,Iohm2,Isat]=aboveth(Vg,Vs,Vd,VT0,beta,kappa);


plot(Vg,Ids);
hold on
plot(Vg,Iohm2);
plot(Vg,Iohm1);
Vgsat=(Vd+kappa*VT0)/kappa;
plot([Vgsat Vgsat],[0 5e-3],'d--');
plot([VT0 VT0],[0 5e-3],'d--');
hold off


%a=get(1,'currentaxes')
%set(a,'YScale','log')

print -deps Ids_vs_Vgs_ohm.eps

figure(2);

plot(Vg,sqrt(Ids));
hold on
plot(Vg,sqrt(Isat));
Vgsat=(Vd+kappa*VT0)/kappa;
plot([Vgsat Vgsat],[0 sqrt(5e-3)],'d--');
plot([VT0 VT0],[0 sqrt(5e-3)],'d--');
hold off

print -deps Ids_vs_Vgs_sat.eps
