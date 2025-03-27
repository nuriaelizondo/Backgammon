from arena import Arena, User, Game
from board import Board, Dice, Move, Jump
import pickle, pytest

arena = Arena('arena.dat', True)


def test_register_unregister_login_logout():
    """Comprova si register, unregister, login i logout funcionen correctament."""
    not_registered_user = User(123456, "Impostor", 10, 10, [])

    # Registrar 6 usuaris
    for i in range(1,7):
        name = 'Player' + str(i)
        arena.register(name)
        assert any(name == user.username for user in arena.registered_users())

    with pytest.raises(Exception): # Comprovar que aixeca una excepció si intentem registrar-nos amb un nom ja agafat
        arena.register('Player1')


    # Iniciar sessió
    for i in range(1,7):
        name = 'Player' + str(i)
        arena.login(name)
        assert any(name == user.username for user in arena.connected_users())

    with pytest.raises(Exception):
        arena.login(not_registered_user.username)


    # Tancar sessió
    user3 = arena.registered_users()[2]
    arena.logout(user3.username)
    assert not any('Player3' == user.username for user in arena.connected_users())

    arena.logout(not_registered_user.username) # No dona error (és el que havíem establert)


    # Donar de baixa a un usuari
    user6 = arena.registered_users()[5]
    arena.unregister(user6)
    assert not any(user6.username == user.username for user in arena.registered_users())

    arena.unregister(not_registered_user) # No dona error (és el que havíem establert)

def test_user_by_name_and_by_id():
    """Comprovar si les funcions user_by_name i user_by_id funcionen correctament."""

    user = arena.registered_users()[0]
    assert user == arena.user_by_name(user.username)
    assert user == arena.user_by_id(user.id)

    with pytest.raises(Exception):
        arena.user_by_name("Omelette")
    with pytest.raises(Exception):
        arena.user_by_id(10)    # Sabem que donarà error perquè no es creen id's tan baixos

def test_game():
    """Comprova que la funció new_game i play funcionen correctament. 
    Indirectament també comprova _update_game."""

    users = arena.registered_users()
    user1, user2, user3, user4, user5 = users
    game12 = arena.new_game(user1, user2)

    with pytest.raises(Exception):
        arena.new_game(user5, user3) # User3 no està connectat
    with pytest.raises(Exception):
        arena.new_game(user5, user5) # No pots jugar contra tu mateix
    with pytest.raises(Exception):
        arena.new_game(user1, user4) # User1 no pot jugar dues partides alhora

    game45 = arena.new_game(user4, user5)

    # Jugar un moviment
    board = game12.board
    move = board.valid_moves()[0] # Agafem el primer moviment vàlid del tauler per jugar-lo
    game12 = arena.play(game12, move)
    assert game12.board.cells() == board.play(move).cells()
    
    # Simulem acabar una partida
    assert user4.wins == 0
    board45 = Board(Dice(3,4), 41, [0,0,-4,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0],0,0)
    game45 = Game(game45.id, game45.seed, game45.cup, game45.players, board45, game45.moves, False)

    game45 = arena.play(game45, Move([Jump(22, 4)]))
    assert not game45.id in arena.current_games()    # Com la partida ja s'ha acabat ja no està a la llista
    assert user4.wins == 1

    # Buscar un joc
    game_searched = arena.find_game(user1, game12.id)
    assert type(game_searched) == Game
    assert game12.id == game_searched.id
    

def test_classification():

    user1, user2, user3, user4, user5 = arena.registered_users()
    arena.unregister(user2)  # Donem de baixa aquests per fer senzills els tests, ja que tots tenen zero wins
    arena.unregister(user3)
    arena.unregister(user5)

    assert arena.classification() == [user4, user1]


with open("arena.dat", "wb") as f:  # Esborrar totes les dades que hem afegir al fitxer per quan tornem a fer els tests.
    pickle.dump(({}, {}, {}, {}), f)