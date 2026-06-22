close all
clear
clc

% Metallic-state S-parameter export (columns: freq[THz], Re(S11), Im(S11)).
% Run from the repository root, or copy the data file next to this script.
Sp=importdata('../../data/S-parameters_metallic.txt');
Fr=Sp(:,1);
S11=Sp(:,2)+1i*Sp(:,3);
R=abs(S11).^2;
A=1-R;

figure(1);
plot(Fr,R,'r','Linewidth',1.5);
hold on;
plot(Fr,A,'b','Linewidth',1.5);
hold off;
set(gca,'Linewidth',1.1);
legend('Reflectance','Absorptance','Position',[0.4 0.4 0.1 0.05])
xlabel('Frequency (THz)');
ylabel('Absorptance / Reflectance');
