clear all
clc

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

%% jacobian
e1 = [0;0;1]; 
e2 = Q1*[0;0;1]; 
e3 = Q1*Q2*[0;0;1]; 
e4 = Q1*Q2*Q3*[0;0;1];

r1 = a1 + Q1*a2 + Q1*Q2*a3 + Q1*Q2*Q3*a4; 
r2 = Q1*a2 + Q1*Q2*a3 + Q1*Q2*Q3*a4; 
r3 = Q1*Q2*a3 + Q1*Q2*Q3*a4; 
r4 = Q1*Q2*Q3*a4; 

J = [zeros(3, 1), e2, e3, zeros(3, 1); e1, cross(e2, r2), cross(e3, r3), e4]; 
J = simplify(vpa(J, 4))