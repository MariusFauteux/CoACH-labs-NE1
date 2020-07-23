%function [I]=tobi(V)
%I is the current flowing out of the side that is connected to the gate.

function [I]=tobi(V)

I_0=1e-15;
U_T=26e-3;
I_1=1e-15;
kappa=0.8;

i=0;
for v=V
  i=i+1;
  if v>=0
   I(i)=I_0 * (exp(kappa *v/U_T)-exp((1-kappa)* -v/U_T));
  else
%   I(i)=-I_0 * (exp(1-kappa * -v/U_T)-exp(kappa * v/U_T));
   I(i)=-I_1 * (exp(-v/U_T)-1);
  end;
end;

%plot(V,I);
%axis([min(V) max(V) -max(I) max(I)]);

%print -deps tobi_elm.eps