Io = 1;
lambda = 1; % lambda can equal anything since it cancels out in the equation.
x = 1.5; % coefficient of lambda(0.5, 1.0, 1.25, 1.5)
beta = 2*pi/lambda;
L = x*lambda;
theta = linspace(0,2*pi,1000);
p = (cos((beta*L)/2 * cos(theta)) - cos((beta*L)/2))./sin(theta);
E = abs(p/max(p));
subplot(2,2,4)% 221,222,223,224 for all 4 coeffiecients
polar(theta,E);
grid on
title('Normalized linear electric field (L = 1.5{\lambda})')