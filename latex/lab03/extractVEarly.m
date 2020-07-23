% script to fit drain conductance and extract early voltages
% CNS Nov 2005, tobi

figure(11); clf
vearlygate=[]; % the computed early voltages
idsatgate=[]; % the computed Idsat's
% data in vd, id, id(:,i) is i'th sweep
for i=1:size(id,2);
    ids=id(:,i);
    ind=find(vds>1.5 &vds<4); % find drain voltages in range 
    vdstofit=vd(ind);
    idstofit=ids(ind);
    idstofit=idstofit'; % row vector
    p=polyfit(vdstofit,idstofit,1);   % fit line to this range
    vearlygate(i)=p(2)/p(1); 	% compute early voltage
    idsatgate(i)=p(2);  % and Idsat
    idsnorm=ids/max(id(:)); % normalize drain current by max current
     plot(vd,idsnorm,'bo',vds,polyval(p,vds')/max(ids(:)),'b-');
   xlabel 'V_{ds}'
    ylabel 'I_{ds}/max(I_{ds})'
    
end
title 'pFET 32/8 drain characteristics'

% plot V_E vs Idsat
figure(12); clf;

semilogx(idsatgate,vearlygate,'ro');
xlabel 'I_{dsat} (A)'
ylabel 'V_E'
title 'pFET 32/8 V_{Early} vs. I_{dsat}'
set(gca,'ylim',[0,inf]);
