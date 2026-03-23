:-ensure_loaded("pokemon_list.pl").
:-ensure_loaded("pokemon_info_attacks.pl").
:-ensure_loaded("pokemon_route.pl").

player_starts(0,0).

adjacent(X, Y, NX, NY) :-
    (NX is X + 1, NY is Y;   % Direita
     NX is X - 1, NY is Y;   % Esquerda
     NX is X, NY is Y + 1;   % Baixo
     NX is X, NY is Y - 1),  % Cima
    between(0, 4, NX),       %  NX entre 0 e 4
    between(0, 4, NY).       %  NY entre 0 e 4
next_rooms(X,Y,Rooms) :-
    route(M),
    findall([Id,Nome,Level,NX, NY,Tipos], 
    (adjacent(X, Y, NX, NY), 
    nth0(NY, M, Linha), 
    nth0(NX, Linha, (Id, Level)), 
    Id \= 0, 
    pokemon(Id, Nome, Tipos)),
    Rooms).
