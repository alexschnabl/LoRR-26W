% 01_basic.lp — assign free robots to free tasks.
%
% Input:  agent(A)      free robot
%         task(T)       free task
%         cost(A,T,C)   robot A needs C moves for task T (only for the nearest tasks)
% Output: assign(A,T)

% every robot takes at most one tasks
{ assign(A,T) : cost(A,T,_) } 1 :- agent(A).

% no task is taken by two robots
:- task(T), #count{ A : assign(A,T) } > 1.

% minimize robots without a task
has_task(A) :- assign(A,_).
#minimize{ 1@2, A : agent(A), not has_task(A) }.

% minimize total distance
#minimize{ C@1, A : assign(A,T), cost(A,T,C) }.

#show assign/2.
