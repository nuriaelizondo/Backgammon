from board import Board, Move, DiceCup, WHITE, BLACK, OptionalPlayer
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
    end: bool

def generate_seed() -> int:
    """Genera un número aleatori entre 1000 i 100000 per fer sevir com a llavor."""

    return randint(1000, 100000)


class Arena:
    _users: dict[str, User]  
    _users_id: dict[int, str]         
    _in: dict[str, User]             
    _current_games: dict[int, Game]   
    _file: str                         

    def __init__(self, file: str, load_data: bool):
        """Contructor de la classe Arena. Rep com a paràmetre el nom d'un fitxer. D'aquest fitxer es carregaran 
        les dades de l'arena i es guardaran a mida que es vagin fent canvis. load_data és un booleà que indica
        si cal agafar dades del fitxer."""

        self._users = {}
        self._users_id = {}
        self._in = {}
        self._current_games = {}
        self._file = file

        if load_data:
            self.load_arena()

    def register(self, username: str) -> None:
        """Registrar un nou usuari, tot donant-li un identificador únic."""

        if username in self._users:
            raise RegistrationError(f'{username} is already taken.')
        
        id = self._generate_id(set(self._users_id))

        user = User(id, username, 0, 0, [])
        self._users[username] = user
        self._users_id[id] = username
        self.save_arena() # Guardar els canvis

        print("User", username, "has been registered successfully.")
    
    def unregister(self, user: User) -> None:
        """Dona de baixa un usuari. Si l'usuari no estava registrat no dona error."""

        self._users.pop(user.username, None)  # No aixeca error si no hi és
        self._users_id.pop(user.id, None)
        self.save_arena()

    def login(self, name: str) -> None:
        """Permet a un usuari entrar a l'aplicació mitjançant el seu nom."""
    
        if name not in self._users:
            raise ValueError("Unregistered user or incorrect username.")
        
        self._in[name] = self._users[name]
        
        self.save_arena()
        print("User", name, "has logged in successfully.")
     
    def logout(self, username: str) -> None:
        """Permet a un usuari sortir de l'aplicació mitjançant el seu nom. 
        Si no havia iniciat sessió no dona error."""
        
        self._in.pop(username, None)
        self.save_arena()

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

        id = self._generate_id(set(self._current_games))
        
        seed = generate_seed()
        cup = DiceCup(seed)
        game = Game(id, seed, cup, (user1, user2), Board(cup.roll()), [], False)

        user1.games.append(game)
        user2.games.append(game)
        self._current_games[id] = game
        
        self.save_arena()
        return game

    def play(self, game: Game, move: Move) -> Game:
        """Permetre als usuaris jugar un moviment en una partida. Precondició: el joc s'ha d'haver creat mitjançant
        la funció new_game. El user1 és el blanc i el user2 és el negre sempre."""

        user1, user2 = game.players[0], game.players[1]
        board, moves = game.board.copy(), game.moves

        if not board.over():
            if board.current() == BLACK:          # Girar el tauler en el cas del jugador negre
                board = board.flip()

            if board.is_valid_move(move):
                moves.append(move)
                board = board.play(move)
            else:
                raise GameError("Invalid move!")
            
            if board.current() == BLACK:          # Tornar a posar el tauler com hauria d'estar
                board = board.flip()

        if board.over():
            self._update_game(board.winner(), user1, user2)
            self._current_games.pop(game.id, None)
            game.board, game.end = board, True

            self.save_arena()  # Actualitzar els nous canvis
            return game
        
        return Game(game.id, game.seed, game.cup, game.players, board, moves, False)
        

    def _update_game(self, winner: OptionalPlayer, user1: User, user2: User) -> None:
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
    
    def current_games(self) -> list[int]:
        "Obtenir la llista dels identificadors de les partides que estan en curs a l'arena. "

        return list(self._current_games)
    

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
        users.sort(key=lambda user: (- user.wins / user.num_games) if user.num_games > 0 else 0)
        return users
    
    def _generate_id(self, exisitng_ids: set[int]) -> int:
        """Genera un identificador, comprovant que no està en un conjunt donat."""
        
        id = randint(100000, 999999)
        while id in exisitng_ids:
            id = randint(100000, 999999)

        return id
    
    def save_arena(self) -> None:
        """Guarda les dades del servidor en un fitxer. No guarda els usuaris connectats perquè 
        representa que es torna a iniciar el servidor."""

        f = open(self._file,'wb')
        pickle.dump((self._users, self._users_id, self._in, self._current_games), f)
        f.close()

    def load_arena(self) -> None:
        """Carrega les dades guardades a un fitxer a l'arena."""

        try:
            f = open(self._file, 'rb')
            if f:
                self._users, self._users_id, self._in, self._current_games = pickle.load(f)
            f.close()

        except:
            print("No previous data found. Starting a new arena...")
