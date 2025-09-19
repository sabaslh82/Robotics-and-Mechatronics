clear all
close all
clc


data = xlsread('pose_data.csv');


timestamps = data(:, 1);
theta_x = data(:, 2);
theta_y = data(:, 3);
quaternion_0 = data(:, 4);
quaternion_1 = data(:, 5);
quaternion_2 = data(:, 6);
quaternion_3 = data(:, 7);



smoothed_theta_x = smoothdata(theta_x);
smoothed_theta_y = smoothdata(theta_y);
smoothed_quaternion_0 = smoothdata(quaternion_0);
smoothed_quaternion_1 = smoothdata(quaternion_1);
smoothed_quaternion_2 = smoothdata(quaternion_2);
smoothed_quaternion_3 = smoothdata(quaternion_3);


figure;


subplot(2, 2, 1);
plot(timestamps, smoothed_theta_x);
xlabel('Time (ms)');
ylabel('Smoothed Theta_x (degrees)');
title('Smoothed Theta_x');


subplot(2, 2, 2);
plot(timestamps, smoothed_theta_y);
xlabel('Time (ms)');
ylabel('Smoothed Theta_y (degrees)');
title('Smoothed Theta_y');


subplot(2, 2, 3);
plot(timestamps, smoothed_quaternion_0, timestamps, smoothed_quaternion_1, ...
     timestamps, smoothed_quaternion_2, timestamps, smoothed_quaternion_3);
legend('Smoothed Quaternion_0', 'Smoothed Quaternion_1', ...
       'Smoothed Quaternion_2', 'Smoothed Quaternion_3');
xlabel('Time (ms)');
ylabel('Smoothed Quaternion Component');
title('Smoothed Quaternion Components');

