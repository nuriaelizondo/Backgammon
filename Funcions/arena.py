from board import Board, Move, DiceCup, WHITE, OptionalPlayer
import human_vs_human
from show import show
from dataclasses import dataclass
from random import randint
import pickle


class RegistrationError(Exception):
    """Errors en el procés de registre. Per exemple intentar registrar-se amb un nom que ja està agafat."""

class GameError(Exception):
    """Errors en la creació d'una nova partida. Ex: jugar contra un mateix, no estar connectat o registrat..."""


@dataclass
class User:
    id: int
    username: str
    wins: int
    num_games: int
    games: list['Game']

    def ended_last_game(self) -> bool:
        """Retorna si l'última partida jugada està acabada o no. Si encara no ha jugat partides retorna True."""

        if not self.games:
            return True
        return self.games[-1].end


@dataclass
class Game:
    id: int
    seed: int
    cup: DiceCup
    players: tuple[User,User]
    board: Board
    moves: list[Move]
    end: bool = False

def generate_seed() -> int:
    """Genera un número aleatori entre 1000 i 100000 per fer sevir com a llavor."""

    return randint(1000, 100000)


class Arena:
    _users: dict[str, User]            # Guardar als REGISTRATS usuaris amb el seu nom com a clau
    _users_id: dict[int, str]          # Veure el nom d'un usuari mitjançant el seu identificador
    _in: dict[str, User]               # Usuaris DINS de l'aplicació
    _current_games: dict[int, Game]    # Partides que estan en curs

    def __init__(self, ):
        """Contructor de la classe Arena."""

    def register(self, username: str) -> None:
        """Registrar un nou usuari, tot donant-li un identificador únic."""

        if username in self._users:
            raise RegistrationError(f'{username} is already taken.')
        
        id = randint(100000, 999999)
        while id in self._users_id:       # Asegurar que no repetim identificador
            id = randint(100000, 999999)

        user = User(id, username, 0, 0, [])
        self._users[username] = user
        self._users_id[id] = username

        print("User", username, "has been registered successfully.")
    
    def unregister(self, user: User) -> None:
        """Dona de baixa un usuari. Si l'usuari no estava registrat no dona error."""

        del self._users[user.username]
        del self._users_id[user.id]

    def login(self, name: str) -> None:
        """Permet a un usuari entrar a l'aplicació mitjançant el seu nom."""
    
        if name not in self._users:
            raise ValueError("Unregistered user or incorrect username.")
        
        self._in[name] = self._users[name]
        
        print("User", name, "has logged in successfully.")
     
    def logout(self, username: str) -> None:
        """Permet a un usuari sortir de l'aplicació mitjançant el seu nom. 
        Si no havia iniciat sessió no dona error."""
        
        del self._in[username]
        print("User", username, "has logged out successfully.")

    def registered_users(self) -> list[User]:
        """Retorna una llista de tots els usuaris registrats."""

        return list(self._users.values())
        
    def connected_users(self) -> list[User]:
        """Retorna una llista de tots els usuaris connectats."""

        return list(self._in.values())

    def user_by_name(self, username: str) -> User:
        """Buscar usuaris pel seu nom. Retorna None si l'usuari no existeix."""

        user =  self._users.get(username, None)
        if user == None:
            raise LookupError("User not found!")
        
        return user

    def user_by_id(self, id: int) -> User:
        """Buscar un usuari pel seu identificador. Retorna None si l'usuari no existeix."""

        name = self._users_id.get(id, None)
        if name == None:
            raise LookupError("User not found!")
        else:
            return self._users[name]
        
    def new_game(self, user1: User, user2: User) -> Game:
        """Crear una nova partida entre dos usuaris. Un usuari no pot jugar contra ell mateix,
        els dos usuaris han d'estar connectats i no poden jugar una partida si ja tenen una començada."""

        if user1 == user2 : 
            raise GameError("You can't play agains yourself!")
        if user1.username not in self._in or user2.username not in self._in:
            raise GameError("Both users must be connected!")
        if not (user1.ended_last_game() and user2.ended_last_game()):
            raise GameError("You can't play two games at the same time!")

        id = randint(100000,999999)
        while id in self._current_games:            # Assegurar que no repetim identificador.
            id = randint(100000,999999)
        
        seed = generate_seed()
        cup = DiceCup(seed)
        game = Game(id, seed, cup, (user1, user2), Board(cup.roll()), [])

        user1.games.append(game)
        user2.games.append(game)
        self._current_games[id] = game

        return game

    def play(self, game: Game, move: Move) -> None:
        """Permetre als usuaris realitzar una partida. Precondició: el joc s'ha d'haver creat mitjançant
        la funció new_game. El user1 és el blanc i el user2 és el negre sempre."""

        user1, user2 = game.players[0], game.players[1]
        print(f'{user1.username} is the white player and {user2.username} is the black player.')

        board = game.board
        show(board)
        while not board.over():
            print(f"{user1.username}! It's your turn.")
            move = human_vs_human.read_move(board)
            game.moves.append(move)
            board = board.play(move)
            board = board.next(game.cup.roll())
            show(board)

            if not board.over():
                print(f"Show us what you've got {user2.username}")
                board = board.flip()
                move = human_vs_human.read_move(board)
                game.moves.append(move)
                board = board.play(move)
                board = board.flip()
                board = board.next(game.cup.roll())
                show(board)

        print(f"Winner: {f'{user1.username}' if board.winner() == WHITE else f'{user2.username}'}")
        print(f"Seed: {game.seed}")

        self._update_games(board.winner(), user1, user2)
        del self._current_games[game.id]

    def _update_games(self, winner: OptionalPlayer, user1: User, user2: User) -> None:
        """Actualitza el nombre de partides guanyades i jugades de dos usuaris donats. 
        Prec: user1 és el que ha jugat amb les blanques, user2 amb les negres."""

        if winner == WHITE:
            user1.wins += 1
        else:
            user2.wins += 1
        
        user1.num_games += 1
        user2.num_games += 1

    def games(self, user: User) -> list[Game]:
        "Obtenir la llista de totes les partides d'un usuari."

        return user.games

    def find_game(self, user: User, id_game: int) -> Game|int:
        """Obtenir una partida en particular d'un usuari. Si és acabada cal retornar llavor del gobelet."""

        if not user.username in self._users:
            raise LookupError("This player is not registered.")

        for game in user.games:
            if game.id == id_game:
                if game.end:
                    return game.seed
                else:
                    return game
                
        raise LookupError("Game not found!")

    def classification(self) -> list[User]:
        """Classificació dels usuaris, ordenats per percentatge de partides guanyades."""

        users = list(self._users.values())
        users.sort(key=lambda user: - user.wins / user.num_games if user.num_games > 0 else 0)
        return users