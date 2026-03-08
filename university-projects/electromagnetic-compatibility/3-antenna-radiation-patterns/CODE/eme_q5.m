lambda = 1; % lambda can equal anything since it cancels out in the equation.
x = 1.5; % coefficient of lambda(0.5, 1.0, 1.25, 1.5)
beta = 2*pi/lambda;
L = x*lambda;
theta = 0.01:0.02:2*pi;
p = (15/pi)*((cos((beta*L)/2 * cos(theta)) - cos((beta*L)/2))./sin(theta)).^2;
Pav = abs(p./max(p));
subplot(2,2,4)% 221,222,223,224 for all 4 coeffiecients
plot(theta*180/pi,10*log10(Pav));
axis([0 360 -30 0]);% vertical axis limited to -30,0
grid on
title('Time-average power density (L = 1.5{\lambda})')
xlabel('Phase (deg)')
ylabel('Magnitude (dB)')
