% Regenerate Supplementary Tables 2-4 of Khan et al. 2018 (Sci Rep 8:9909) in MATLAB or GNU Octave
% and compare every cell with supplementary_tables_2_4.csv.
% MATLAB: rng('default') is the Mersenne Twister seeded with 5489. Octave reaches the same
% stream only after loading the state in mt19937_seed5489_state.txt.

if exist('OCTAVE_VERSION', 'builtin')
  rand('state', load('mt19937_seed5489_state.txt'));
else
  rng('default');
end

% Table 3 of the paper (trial 1): rows d1-d10, columns 0 V, 0.5 V, 1.0 V ... 4.5 V
T3 = [0 0.6 2.5 6.0 8.0 10.5 12.6 14.9 15.5 16.0
      0 0.7 2.6 6.0 8.2 10.2 12.4 14.2 16.0 16.3
      0 0.5 1.9 5.8 8.5 10.6 12.6 14.0 15.4 16.2
      0 0.8 2.0 5.5 7.8 10.1 12.7 13.8 15.7 16.1
      0 0.7 2.1 5.8 7.6 10.9 12.1 14.5 15.8 15.8
      0 0.9 1.8 5.4 7.4 10.0 12.9 14.3 15.4 15.9
      0 0.4 1.9 5.8 7.6 10.3 12.4 14.7 15.9 16.0
      0 0.6 1.8 5.8 7.5 10.0 12.2 14.6 15.2 16.1
      0 0.7 2.2 5.5 7.3 10.2 12.0 14.0 15.4 16.2
      0 0.5 2.1 5.8 7.8 10.0 12.0 13.9 15.8 16.0];

b_low = [0.744505 0.77336 0.78438];   % 0 V and 0.5 V columns, trials 2-4
b_mid = [4.0123 4.019619 4.05806];    % 1.0-3.5 V columns, trials 2-4
skip  = [7828 190 50];                % draws before each trial's scale draw

gen = zeros(30, 10);
for t = 1:3
  rand(1, skip(t));                   % draws not used by these tables
  s = rand;                           % scale draw; 4.0-4.5 V multiplier is 0.2*s
  B = [b_low(t) b_low(t) b_mid(t)*ones(1, 6) 0.2*s 0.2*s];
  gen(10*t-9:10*t, :) = T3 + rand(10, 10) .* B;   % rand(10,10) fills column by column
end

fid = fopen('supplementary_tables_2_4.csv');
c = textscan(fid, ['%s %d %s' repmat(' %f', 1, 10)], 'Delimiter', ',', 'HeaderLines', 1);
fclose(fid);
pub = [c{4:13}];

printed = round(gen * 1e4) / 1e4;
ok = abs(printed - pub) < 1e-9 & abs(pub - gen) <= 5e-5;
for t = 1:3
  fprintf('Supplementary Table %d: %d of 100 cells reproduced\n', t + 1, nnz(ok(10*t-9:10*t, :)));
end
fprintf('largest |published - generated|: %.2e\n', max(abs(pub(:) - gen(:))));
fprintf('%d of %d published cells reproduced in MATLAB/Octave.\n', nnz(ok), numel(ok));
if nnz(ok) ~= numel(ok)
  exit(1);
end
