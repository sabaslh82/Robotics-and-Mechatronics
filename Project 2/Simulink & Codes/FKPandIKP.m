clear all
clc
%% FKP

% Write your code here 
syms b1 theta2 theta3 b4 

% D-H parametes
a=[0,400,250,0];
b=[b1, 257.7, 0,b4];
alpha=[pi/2,0,0,0];
theta=[0,theta2,theta3,0];

% Rotation matrix
Q1=round(Qfunc(1,theta,alpha));
Q2=Qfunc(2,theta,alpha);
Q3=Qfunc(3,theta,alpha);
Q4=Qfunc(4,theta,alpha);

% transition+matrix
a1=afunc(1,a,b,theta);
a2=afunc(2,a,b,theta);
a3=afunc(3,a,b,theta);
a4=afunc(4,a,b,theta);

T1=[Q1,a1;zeros(1,3),1];
T2=[Q2,a2;zeros(1,3),1];
T3=[Q3,a3;zeros(1,3),1];
T4=[Q4,a4;zeros(1,3),1];

% Final Matrix (Q,P,T)
Q=Q1*Q2*Q3*Q4;
P=a1+Q1*a2+Q1*Q2*a3+Q1*Q2*Q3*a4;
T=T1*T2*T3*T4;
Q = simplify(vpa(Q, 4))
P = simplify(vpa(P, 4))
T = simplify(vpa(T, 4))


%% IKP

% Write your code here 

% Known parametes
syms x y z phi

% equations
eq1 = x == P(1); 
eq2 = y == P(2); 
eq3 = z == P(3); 
eq4 = phi == theta2 + theta3;

% solve equations
sol = solve([eq1, eq2, eq3, eq4] , [b1, theta2, theta3, b4])