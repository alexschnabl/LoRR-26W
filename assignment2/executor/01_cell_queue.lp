% 01_cell_queue.lp — cell queue: which robots move this tick?
%
% Input:  turns(R)        next move of robot R is a turn
%         enters(R,C)     next move of robot R enters cell C
%         queue(C,P,R)    robot R has position P in queue of cell C (0 = first)
% Output: go(R)

% turning always allowed
go(R) :- turns(R).

% enter cell only if first in its queue
go(R) :- enters(R,C), queue(C,0,R).

#show go/1.
