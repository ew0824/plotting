%% Load Cosmo Data

com_file = 'data/test3_joint_log.csv';
com_data = readtable(com_file);

% Set data range
start_t = 655;
end_t = 1117;
com_x = com_data.com_x(start_t:end_t);
com_y = com_data.com_y(start_t:end_t);
cosmo_time = com_data.time(start_t:end_t);
t_i = cosmo_time(1);
cosmo_time = cosmo_time - t_i;

% Joint Motions
cosmo_shoulder_pitch_l = com_data.shoulder_pitch_l(start_t:end_t);
cosmo_shoulder_roll_l = com_data.shoulder_roll_l(start_t:end_t);
cosmo_elbow_pitch_l = com_data.elbow_pitch_l(start_t:end_t);
cosmo_shoulder_pitch_r = com_data.shoulder_pitch_r(start_t:end_t);
cosmo_shoulder_roll_r = com_data.shoulder_roll_r(start_t:end_t);
cosmo_elbow_pitch_r = com_data.elbow_pitch_r(start_t:end_t);
cosmo_z_head_pan = com_data.z_head_pan(start_t:end_t);
cosmo_z_head_tilt = com_data.z_head_tilt(start_t:end_t);

%% Plot Colors!

figure;
blue = [0 0.4470 0.7410];
red = [0.6350 0.0780 0.1840];
green = [0.4660 0.6740 0.1880];

%% Plot Change in COM vs. Time

% Calculate change in COM
initial_com = [com_x(1), com_y(1)];
com_distance = sqrt((com_x - initial_com(1)).^2 + (com_y - initial_com(2)).^2);
com_dist_mm = com_distance * 1000;

% Plot
subplot(3,1,1);
plot(cosmo_time, com_dist_mm, "Color", blue);
ylim([0.0 35.0])
xlim([0.0 16.0])
xlabel('$\textbf{Time [s]}$', 'interpreter', 'latex');
ylabel('$\textbf{Distance [mm]}$', 'interpreter', 'latex');
title('$\textbf{Cosmo Distance From Center of Mass}$', 'interpreter', 'latex');
grid on;

%% Load Artemis Data

com_file = 'data/artemis_joint_log.csv';
com_data = readtable(com_file);

% Set data range
start_t = 238;
end_t = 691;
com_x = com_data.com_x(start_t:end_t);
com_y = com_data.com_y(start_t:end_t);
artemis_time = com_data.time(start_t:end_t);
t_i = artemis_time(1);
artemis_time = artemis_time - t_i;

%% Plot Change in COM vs. Time

% Calculate change in COM
initial_com = [com_x(1), com_y(1)];
com_distance = sqrt((com_x - initial_com(1)).^2 + (com_y - initial_com(2)).^2);
com_dist_mm = com_distance * 1000;

% Plot
subplot(3,1,2);
plot(artemis_time, com_dist_mm, "Color", blue);
xlim([0.0 16.0])
ylim([0.0 6.0])
xlabel('$\textbf{Time [s]}$', 'interpreter', 'latex');
ylabel('$\textbf{Distance [mm]}$', 'interpreter', 'latex');
title('$\textbf{Artemis Distance From Center of Mass}$', 'interpreter', 'latex');
grid on;

%% Plot Joint Motion

subplot(3,1,3);
plot(cosmo_time, cosmo_shoulder_pitch_l); hold on;
plot(cosmo_time, cosmo_shoulder_roll_l);
plot(cosmo_time, cosmo_elbow_pitch_l);
plot(cosmo_time, cosmo_shoulder_pitch_r);
plot(cosmo_time, cosmo_shoulder_roll_r);
plot(cosmo_time, cosmo_elbow_pitch_r);
plot(cosmo_time, cosmo_z_head_pan);
plot(cosmo_time, cosmo_z_head_tilt);
xlim([0.0 16.0])
hold off;
xlabel('$\textbf{Time [s]}$', 'interpreter', 'latex');
ylabel('$\textbf{Joint Position [rad]}$', 'interpreter', 'latex');
title('$\textbf{Joint Motion Sequence}$', 'interpreter', 'latex');
legend_entries = {'Shoulder Pitch L', 'Shoulder Roll L', 'Elbow Pitch L', 'Shoulder Pitch R', 'Shoulder Roll R', 'Elbow Pitch R', 'Z Head Pan', 'Z Head Tilt'};
%legend(legend_entries, 'Location', 'best', 'interpreter', 'latex', BackgroundAlpha=1.0);
grid on;