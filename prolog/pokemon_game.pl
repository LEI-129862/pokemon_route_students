:-ensure_loaded("pokemon_list.pl").
:-ensure_loaded("pokemon_info_attacks.pl").
:-ensure_loaded("pokemon_route.pl").

player_starts(0,0).

% posiçoes adjacentes.
adjacent(X, Y, NX, NY) :-
    (NX is X + 1, NY is Y;   % Direita
     NX is X - 1, NY is Y;   % Esquerda
     NX is X, NY is Y + 1;   % Baixo
     NX is X, NY is Y - 1),  % Cima
    between(0, 4, NX),       %  NX entre 0 e 4
    between(0, 4, NY).       %  NY entre 0 e 4

% buscar elemento duma lista
elemento_indice(0,[H|_],H)

elemento_indice(N,[_|T],H) :-
    N > 0,
    N1 is N - 1,
    elemento_indice(N1, Cauda, Elemento).


next_rooms(X,Y,Rooms) :-
    route(M),
    findall([Id,Nome,Level,NX, NY,Tipos], 
    (adjacent(X, Y, NX, NY), 
    elemento_indice(NY, M, Linha), 
    elemento_indice(NX, Linha, (Id, Level)), 
    Id \= 0, 
    pokemon(Id, Nome, Tipos)),
    Rooms).
