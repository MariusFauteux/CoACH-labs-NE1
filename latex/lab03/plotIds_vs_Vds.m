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
Vd=0:0.1:5;

figure(1);
clf;
hold on

for Vg=2:0.1:3

  [Ids,Iohm1,Iohm2,Isat]=aboveth(Vg,Vs,Vd,VT0,beta,kappa);

  plot(Vd,Ids);

end; %for

Vg=2:0.1:3;

plot((kappa*(Vg-VT0)),beta/2/kappa*((kappa*(Vg-VT0)-Vs).^2),'d');

hold off

%a=get(1,'currentaxes')
%set(a,'YScale','log')

print -deps Ids_vs_Vds.eps