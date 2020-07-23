function [V_out,V_C,I_amp]=hyst_diff(V_in,C,g,timestep)

V_C(1)=0;
top=size(V_in,2);
for i=1:size(V_in,2)
I_b=1e-8;

  I_amp(i)=max(-I_b,min(I_b,g*(V_in(i)-V_C(i))));
  if (i<top)
    V_C(i+1)=V_C(i)+1/C*I_amp(i)*timestep;
  end;
  V_out(i)=V_C(i)+numinv('tobi',I_amp(i),-5,5);
  i
end;
