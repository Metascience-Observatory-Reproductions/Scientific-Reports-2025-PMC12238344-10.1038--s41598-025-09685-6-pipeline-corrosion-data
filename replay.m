% Regenerate Table 2, columns X1-X5, of Xu, Huang & Zhao (2025), Sci Rep 15:24498, and compare
% every printed cell. Runs in MATLAB and in GNU Octave.
%
% In MATLAB this is the whole recipe: rng(9), two rand columns, three randn columns of 285
% values each. It also checks that MATLAB's randn gives the values stored in
% matlab_randn_seed9.csv.
% In Octave, rand reproduces MATLAB's stream after loading the Mersenne Twister state in
% mt19937_seed9_state.txt, but Octave's randn uses a different transform, so the randn values
% are read from matlab_randn_seed9.csv (exported from MATLAB R2026b).

n = 285;
if exist('OCTAVE_VERSION', 'builtin')
  rand('state', load('mt19937_seed9_state.txt'));
  X1 = 108.9 + 12.4*rand(n,1);
  X2 = 6.03 + 0.95*rand(n,1);
  e = dlmread('matlab_randn_seed9.csv', ',', 1, 0);
  z = e(565:565+3*n-1, 2);       % randn values 565-1419 (see checks.py, check 2)
  src = 'Octave: rand from the MT19937 state, randn from matlab_randn_seed9.csv';
else
  rng(9);
  X1 = 108.9 + 12.4*rand(n,1);
  X2 = 6.03 + 0.95*rand(n,1);
  z = randn(3*n,1);
  e = dlmread('matlab_randn_seed9.csv', ',', 1, 0);
  fprintf('MATLAB randn equals matlab_randn_seed9.csv values 565-1419: %d\n', isequal(z, e(565:565+3*n-1, 2)));
  src = 'MATLAB: rng(9); rand; randn';
end
X3 = abs(0.04669 + 0.026712*z(1:n));
X4 = 3.31593 + 1.30808*z(n+1:2*n);
X5 = 37.1202 + 0.7547*z(2*n+1:3*n);

G = [X1(1:20) X2(1:20) X3(1:20) X4(1:20) X5(1:20)];
pub = [109.03 6.5100 0.0717 1.1824 35.887;
       115.12 6.3578 0.0370 1.6696 37.932;
       115.05 6.2169 0.0838 3.2597 37.306;
       110.56 6.3860 0.1065 1.4988 36.520;
       110.66 6.5301 0.0535 2.5883 37.896;
       111.61 6.7053 0.0469 2.3399 37.767;
       114.09 6.5905 0.0565 4.8084 37.097;
       111.98 6.6371 0.0581 3.4667 37.389;
       109.94 6.6036 0.0153 0.3675 36.282;
       113.18 6.3849 0.0608 4.3186 37.838;
       110.97 6.3393 0.0507 4.0981 37.618;
       119.79 6.5631 0.0277 7.5143 39.429;
       120.69 6.7422 0.0089 3.8390 36.699;
       109.38 6.9032 0.1080 4.4791 37.205;
       117.57 6.8163 0.1083 1.8707 34.693;
       116.00 6.5560 0.0337 5.5114 36.578;
       120.04 6.8136 0.0352 1.1180 36.513;
       117.17 6.0568 0.0052 5.7569 36.708;
       115.69 6.7876 0.0302 3.3667 36.601;
       117.61 6.2195 0.0345 4.9774 36.867];
dec = [2 4 4 4 3;
       2 4 4 4 3;
       2 4 4 4 3;
       2 4 4 4 3;
       2 4 4 4 3;
       2 4 4 4 3;
       2 4 4 4 3;
       2 4 4 4 3;
       2 4 4 4 3;
       2 4 4 4 3;
       2 4 4 4 3;
       2 4 4 4 3;
       2 4 4 4 3;
       2 4 4 4 3;
       2 4 4 4 3;
       2 4 4 4 3;
       2 4 4 4 3;
       2 4 4 4 3;
       2 4 4 4 3;
       2 4 4 4 3];
good = abs(pub - G) <= 0.5*10.^(-dec) + 1e-12;
names = {'X1','X2','X3','X4','X5'};
for j = 1:5
  fprintf('%s: %d of 20 cells reproduced\n', names{j}, nnz(good(:,j)));
end
fprintf('(%s)\n', src);
fprintf('\n%d of %d published cells in Table 2 (columns X1-X5, rows 1-20) reproduced in MATLAB/Octave.\n', nnz(good), numel(good));
if nnz(good) ~= numel(good)
  exit(1);
end
