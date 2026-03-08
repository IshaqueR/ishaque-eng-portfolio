Io = 1;
lambda = 1; % lambda can equal anything since it cancels out in the equation.
x = 1.5; % coefficient of lambda(0.5, 1.0, 1.25, 1.5)
beta = 2*pi/lambda;
L = x*lambda;
z = -L/2:L/200:L/2;
Iz = Io*sin(beta*(L/2 - abs(z)));
subplot(2,2,4)% 221,222,223,224 for all 4 coeffiecients
plot(z,Iz);
grid on
axis([-L/2 L/2 -1 1])% vertical axis limited to -1,1
title('Dipole current I(z) (L = 1.5{\lambda})')
xlabel('Length (m)')
ylabel('Current (A)')

