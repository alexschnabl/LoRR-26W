% 02_window.lp — how many staged moves of every robot fit in next window?
%
% Input:  w                  steps in window
%         moves(R,N)         robot R has N staged moves
%         visit(C,P,R,I,J)   position P in queue of cell C: robot R enters with move I, leaves with move J
% Output: keep(R,I)          robot R keeps first I moves

% done(R,I,T): robot R finished move I after T steps
done(R,0,0..w) :- moves(R,_).
{ done(R,I,I..w) } :- moves(R,N), I = 1..N.

% move before must be done
:- done(R,I,T), I > 0, not done(R,I-1,T-1).

% robot before in queue must have left cell
:- done(R,I,T), visit(C,P,R,I,_), visit(C,P-1,S,_,J), not done(S,J,T-1).

% maximize finished moves
#maximize{ 1,R,I : done(R,I,w) }.

% try to finish every move first
#heuristic done(R,I,T). [1,true]

% last finished move
keep(R,I) :- done(R,I,w), not done(R,I+1,w).

#show keep/2.
