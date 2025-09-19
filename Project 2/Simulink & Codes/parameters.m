clc
clear all
close all

syms b1 theta2 theta3 b4
syms b1_dot theta2_dot theta3_dot b4_dot b1_ddot theta2_ddot theta3_ddot b4_ddot

%% Physical Data
g = 9.81;

% Link0
mass_link0 = 0.8;
com_link0_ros = [0.0000000e+00 0.0000000e+00 0.0000000e+00]';
I0_ros = [0.44 , 0.0           , 0.0
            0.0         ,  0.003, 0.0
         0.0 ,  0.0          , 0.44];
% Link1
mass_link1 = 0.8;
com_link1_ros = [0.15 0.08 0.1]';
I1_ros = [2000 , 2.0           , 160
            2.0         ,  3000, 1.0
         160 ,  1.0          , 2000].*(10^(-6));
% Link2
mass_link2 = 1.2;
com_link2_ros = [0.35 0.1 0.25]';
I2_ros = [1600 , -0.25, -1200
     -0.25,  30000, 0.05
     -1200,  0.05, 30000].*(10^(-6));
% Link3
mass_link3 = 0.85;
com_link3_ros = [0.45 0.1 0.3]';
I3_ros = [6000, -0.3, 1300
      -0.3, 15000, -0.3
     1300, -0.3, 12000].*(10^(-6));
% Link4
mass_link4 = 0.15;
com_link4_ros = [0.65 0.02 0.4]';
I4_ros = [3000, 0.07, 0.04
         0.07,  3000,  0.1
         0.04,  0.1,  20].*(10^(-6));

%% D-H Form
% T = [Q,P;0,1];
% Com_dh = T*Com_link
% I_dh = Q*I*Q'
theta = [b1; theta2; theta3; b4];
theta_dot = [b1_dot; theta2_dot; theta3_dot; b4_dot];
theta_ddot = [b1_ddot; theta2_ddot; theta3_ddot; b4_ddot];


%link1
av1 = [zeros(3, 1); 1];
av1 = av1(1:3);
T = [Qx(pi/2), [-0.2;0;0];[zeros(1, 3), 1]];

com1_dh = T*[com_link1_ros;1];
com1_dh = com1_dh(1:3);
I_dh1 = T(1:3, 1:3)*(I1_ros + mass_link1*(T(1:3,4).'*T(1:3,4)*eye(3)-T(1:3,4)*T(1:3,4).'))/T(1:3,1:3);

%link2
T = T*[eye(3),[0.2;0.080;0.078];[0,0,0,1]]*[[cos(theta2),-sin(theta2),0;sin(theta2),cos(theta2),0;0,0,1],[0;0;0];[0,0,0,1]];

av2 = T*[0;0;0;1];
av2 = av2(1:3);
T = T*[eye(3),[-0.073;-0.083;-0.079]; [0,0,0,1]];
com2_dh = T*[com_link2_ros;1];
com2_dh = com2_dh(1:3);
I_dh2 = T(1:3,1:3)*(I2_ros + mass_link2*(T(1:3,4).'*T(1:3,4)*eye(3)-T(1:3,4)*T(1:3,4).'))/T(1:3,1:3);

%link3
T = T*[eye(3),[0.47;0.09;0.2];[0,0,0,1]]* [[cos(theta3),-sin(theta3),0;sin(theta3),cos(theta3),0;0,0,1],[0;0;0];[0,0,0,1]];

av3 = T*[0;0;0;1];
av3 = av3(1:3);
T = T*[eye(3),[-0.4;-0.09;-0.2];[0,0,0,1]];
com3_dh = T*[com_link3_ros;1];
com3_dh = com3_dh(1:3);
I_dh3 = T(1:3,1:3)*(I3_ros + mass_link3*(T(1:3,4).'*T(1:3,4)*eye(3)-T(1:3,4)*T(1:3,4).'))/T(1:3,1:3);

%link4
T = T*[eye(3),[650e-3;70e-3;280e-3];[0,0,0,1]]*[eye(3),[0;0;b4];[0,0,0,1]];

av4 = T*[0;0;0;1];
av4 = av4(1:3);
T = T*[eye(3),[-650e-3;0;-345e-3];[0,0,0,1]];
com4_dh = T*[com_link4_ros;1];
com4_dh = com4_dh(1:3);
I_dh4 = T(1:3,1:3)*(I4_ros + mass_link4*(T(1:3,4).'*T(1:3,4)*eye(3)-T(1:3,4)*T(1:3,4).'))/T(1:3,1:3);

%% First dot ( Write W and N vectors)

W1 = [0;0;0];
W2 = [0;0;theta2_dot];
W3 = [0;0;theta3_dot];
W4 = [0;0;0];

N1 = [0; b1_dot; 0];
N2 = N1 + cross(W2, com1_dh - av2);
N3 = N1 + cross(W2, av3 - av2) + cross(W3, com3_dh - av3);
N4 = N1 + cross(W2, av3 - av2) + cross(W3, com4_dh - av3) + [0;0;b4_dot];
%% Final calculation ( Energy eq. - Use the paper )

% Write your code here
% Kinetic energy
T1 = 0.5 * mass_link1 * (N1)'*N1 + 0.5 * W1'*I_dh1*W1;
T2 = 0.5 * mass_link2 * (N2)'*N2 + 0.5 * W2'*I_dh2*W2;
T3 = 0.5 * mass_link3 * (N3)'*N3 + 0.5 * W3'*I_dh3*W3;
T4 = 0.5 * mass_link4 * (N4)'*N4 + 0.5 * W4'*I_dh4*W4;
T = T1 + T2 + T3 + T4;

% potential energy
V = mass_link4*g*b4;
%% Euler-Lagrange equations (jacobian etc. )

% Write your code here
Lag = T - V;
variables = [b4, b1_dot, theta2_dot, theta3_dot, b4_dot];

j1 = jacobian(diff(Lag, b1_dot), variables);
j2 = jacobian(diff(Lag, theta2_dot), variables);
j3 = jacobian(diff(Lag, theta3_dot), variables);
j4 = jacobian(diff(Lag, b4_dot), variables);

Fb1 = j1(1)*b4_dot + j1(2)*b1_ddot + j1(3)*theta2_ddot + j1(4)*theta3_ddot + j1(5)*b4_ddot - diff(Lag, b1);
Tt2 = j2(1)*b4_dot + j2(2)*b1_ddot + j2(3)*theta2_ddot + j2(4)*theta3_ddot + j2(5)*b4_ddot - diff(Lag, theta2);
Tt3 = j3(1)*b4_dot + j3(2)*b1_ddot + j3(3)*theta2_ddot + j3(4)*theta3_ddot + j3(5)*b4_ddot - diff(Lag, theta3);
Fb4 = j4(1)*b4_dot + j4(2)*b1_ddot + j4(3)*theta2_ddot + j4(4)*theta3_ddot + j4(5)*b4_ddot - diff(Lag, b4);

%% Matlab Function

% For example, this code, convert your ForceandTorques Matrix equations to "OpenMan_torquesandforce" function to use later
% This will generate a function that output your calculations based on yuour symbolic inputs
ForceandTorques = [Fb1;Tt2;Tt3;Fb4];
ForceandTorques = simplify(ForceandTorques);
matlabFunction(ForceandTorques,'File','OpenMan_torquesandforce');