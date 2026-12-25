% 02_heuristic.lp — added to 01_basic.lp: clingo tries the shortest distances first.

% when clingo has to guess, assign the robot and task with the smallest cost
#heuristic assign(A,T) : cost(A,T,C). [10000-C,true]
