# Backgammon projecte AP2
## Presentació/descripció 
Aquest projecte consisteix en el desenvolupament del nucli d'un servidor de **Backgammon**.

El sistema gestiona la lògica del joc, incloent-hi la validació de moviments, torns dels jugadors... És a dir, assegura que es compleixen les normes del joc. Permet jugar partides entre dos humans, un humà contra un bot i partides de bot contra bot. A més, s'ha creat un mòdul específic per poder gestionar usuaris i partides.

Finalment, s'han desenvolupat proves unitàries per assegurar el funcionament correcte de les funcions principals.

## Estructura

El projecte consta de quatre grans parts:

+ `board.py`: mòdul en el qual s'implementa la classe Board, que aplica tota la lògica del joc.
- `human_vs_human`: programa que permet jugar una partida entre dues persones des de la terminal de l'ordinador.
* `bot.py`: implementació d'un bot, on, donat un tauler retorna el millor moviment. Aquest bot permet jugar partides d'humà contra bot i bot contra bot.
+ `arena.py`: permet emmagatzemar usuaris i disputar partides entre aquests.

En aquest document estan explicats amb més detall els diferents aspectes que s'han tingut en compte en aquestes diferents parts. Principalment, s'esmenten les decisions de disseny que s'han pres i s'explica detalladament l'estructura de parts del programa per si es necessita en algun moment aquesta informació. 

Abans d'això hi ha un petit apartat per aprendre com s'han d'escriure els moviments per jugar.


## Com jugar?
Abans d'intentar jugar cal tenir clares les regles del joc, en aquest enllaç les podeu trobar ben explicades:  https://www.bkgm.com/rules.html

Per tal de poder jugar s'ha d'executar el programa `human_vs_human` (si es vol jugar persona contra persona) o el programa `human_vs_bot` (si es vol jugar contra la màquina) a la terminal. Els moviments es llegeixen a través de la funció `read_move()`. Els moviments que es volen fer en una tirada s'han de posar tots **a la mateixa línia**. Has de posar de quin punt a quin punt vols anar. Escrivint cada moviment amb el seu inici i el seu final. Els números que s'han de posar són els que apareixen al tauler (de l'1 al 24). Per treure fitxes de la barra es considera que és la posició -1.

> [!WARNING]
> Si vols treure fitxes fora i es passen del 24, NO s'ha de posar sempre 25. S'ha de posar el que sumarien els daus **exactament**.

Pel que fa a aquest últim avís... Si per exemple tenim una fitxa a la posició 22 i com a dau tenim un 5, per treure-la fora hauríem de posar: 22 27. (22 + 5 = 27)
Finalment, si no hi ha moviments vàlids cal prémer ENTER.

Les fitxes vermelles corresponen al jugador blanc i les fitxes verdes al jugador verd. El blanc va d'esquerra a dreta i el negre a l'inrevés. Veureu que quan és el torn del jugador negre els números de les caselles van cap a l'altre sentit, és per facilitar a aquest jugador les seves tirades.


**Exemple per escriure moviments**
![terminal](images/Moviments1.png 'terminal')

És el torn del blanc. Suposem que volem moure de la 12 a la 19 utilitzant els dos daus en la mateixa fitxa.

        >>> 12 14  14 19 # primer utilitzem el dau 2 i després el cinc, fent una parada a la casella 14
        >>> 12 19        # Això seria incorrecte

Volem moure de la 17 a la 22 i de la 1 a la 3.

        >>> 17 22  1 3
        >>> 1 3  17 22       # En aquest cas les dues entrades són correctes


**Exemple treure de la barra i daus dobles**
![terminal](images/ex_bar.png 'terminal')

Torn del negre. Fixeu-vos com les caselles van en sentit contrari. Hem de treure una fitxa de la barra i a més tenim daus dobles. La tirada ha de començar amb -1 obligatòriament. Alguns moviments **vàlids** serien:

        >>> -1 5  5 10  10 15  17 22
        >>> -1 5  13 18  12 17  12 17


Alguns moviments **incorrectes**:

        >>> 8 13  8 13  13 18  13 18       # No hem tret la de la barra
        >>> 8 13  -1 5  13 18  13 18       # La de la barra ha de ser la primera en sortir
        >>> -1 5                           # Moviment massa curt, s'han d'utilitzar tots els daus possibles    

**Exemple treure fitxes fora**
![terminal](images/bear_off.png 'terminal')

És el torn del negre. Suposem que volem moure de la 22 a fora i la 22 una altra vegada fora.

        >>> 22 25  22 28    # Correcte
        >>> 22 25  22 25    # Incorrecte -> s'han de sumar exactament els daus



## Board
### Valid_moves
La funció `valid_moves()` es recolza en quatre funcions auxiliars per tal de poder donar tots els moviments vàlids del tauler. En primer lloc, `valid_moves_not_double` prepara les possibles combinacions de salts amb uns daus donats. Prova a moure dues vegades la mateixa fitxa, i després prova a moure una segona diferent. Abans d'afegir el moviment es crida a `add_if_valid`. Si una vegada es proven totes les combinacions la llista segueix buida, aleshores es proven els moviments amb només un dau (el més gran), i si continua buida, aleshores es prova amb el més petit.

+ **_valid_moves_not_double:** genera les combinacions inicials
- **_add_if_valid:** s'encarrega d'afegir el moviment si és vàlid, això ho fa cridant `validate`
* **_validate:** comprova que el moviment és vàlid amb la certesa que aquest moviment ha estat generat per `valid_moves_not_double`. Per tant, hi ha coses que no comprova, com per exemple que s'utilitzin els daus que han tocat a la tirada. Com coneixem els moviments que arriben a `validate`, tenim la garantia que algunes coses no passaran.
- **_valid_moves_double:** prova a fer els primers dos moviments, generant-los amb `valid_moves_not_double`. Per cada moviment, el juga en un tauler intermig i torna a general els moviments vàlids "simples" d'aquest nou tauler. Per acabar, junta els primers dos moviments amb els dos últims (totes les combinacions) intentant evitar repeticions.

> [!IMPORTANT]
> Totes quatre són funcions privades perquè individualment NO retornarien els moviments vàlids per tots els cassos. Com ja he dit, són funcions auxiliars.

Finalment, `valid_moves` simplement el que fa és distingir si s'ha de fer un moviment amb daus dobles o no.

### Altres funcions
Per poder implementar la lògica del joc, he hagut de crear altres funcions privades específiques: `_can_bear_of`, `_occupied` i `_opponent`. Totes tres són funcions prou senzilles, és a dir, amb veure l'especificació de cadascuna ja és prou per saber què fan.

## El bot
Per fer el bot he implementat la funció `score`, que donat un tauler et retorna la seva puntuació, tal com s'indicava a la pràctica. El bot escull el moviment que dona lloc al tauler de millor puntuació.
Per puntuar un tauler he tingut en compte les següents coses: 

- Fitxes que es queden soles, especialment si es troben en posicions avançades del tauler
- Matar fitxes de l'adversari
- Treure fitxes fora (bear off)

Implícitament, també es té en compte avançar les fitxes més llunyanes. Això es deu a que, si dos taulers tenen la mateixa puntuació, el "bot" escollirà sempre el que ha aparegut primer al llistat de moviments vàlids. Com `valid_moves` genera els moviments en ordre de caselles creixent, els primers moviments que apareixen són els de les fitxes que estan al principi.

Pel que fa als aspectes que he comentat abans, he puntuat positivament treure fitxes fora i matar l'adversari, però aquesta última acció no suma tant. He decidit fer-ho així perquè sinó es feia massa pesat si el bot matava tota l'estona. A més, no sempre surt a compte matar. Deixar fitxes soles (bloats) penalitza. Aquesta penalització es fa per trams; com més avançada està la fitxa pitjor. 

## Arena
Aquest últim mòdul és el que la pàctica deixava més lliure. He decidit implementar les classes `User` i `Game` mitjançant dataclasses:

        ```python
        @dataclass
        class User:
            id: int
            username: str
            wins: int
            num_games: int
            games: list['Game']
        ```
La classe `User` consta de 5 paràmetres. **Id** és l'identificador, que és un número aleatori prou gran que serveix per diferenciar usuaris. Aquest és únic. El **username** (nom d'usuari) he decidit que també ha de ser únic, igual que passa en molts jocs. Utilitzar nom d'usuari permet posar noms més creatius i originals que no pas si poses el teu nom normal. **wins** indica quantes partides ha guanyat l'usuari i **num_games** quantes n'ha jugat. Finalment, **games** és el llistat de totes les partides que ha jugat.

        ```python
        @dataclass
        class Game:
            id: int
            seed: int
            cup: DiceCup
            players: tuple[User,User]
            board: Board
            moves: list[Move]
            end: bool
        ```
La classe `Game` serveix per emmagatzemar una partida entre dos jugadors. Consta de 7 paràmetres. **id** és l'identificador que funciona de forma idèntica al dels usuaris. **seed** guarda el valor de la llavor del joc. **cup** serveix per poder anar tirant els daus amb aquella llavor inicial. **players** indica quins són els dos jugadors que duen a terme la partida, el primer jugador sempre és el blanc. **board** és el tauler del joc. **moves** és el llistat de tots els moviments realitzats a la partida i **end** indica si la partida està acabada o no.

La classe `Arena` té aquesta estructura:

        ```python
        class Arena:
        _users: dict[str, User]            # Guardar els usuaris REGISTRATS amb el seu nom com a clau
        _users_id: dict[int, str]          # Veure el nom d'un usuari mitjançant el seu identificador
        _in: dict[str, User]               # Usuaris DINS de l'aplicació
        _current_games: dict[int, Game]    # Partides que estan en curs
        _file: str                         # Guardar la informació de l'arena en un fitxer
        ```

En aquest cas, els atributs són privats perquè no volem que la gent hi tingui accés. Dins d'aquesta classe es demanava la implementació de certes funcions. Totes elles estan ben especificades dins del mòdul `arena.py`. No obstant això, hi ha dues funcions a comentar:

* **new_game:** crea una nova partida entre dos usuaris i comprova que aquesta partida es pot dur a terme.
* **play:** permet aplicar un moviment a la partida (és a dir, permet jugar una partida si l'apliquem repetides vegades) amb la precondició que aquella partida hagi estat creada amb `new_game`, perquè és aquesta última la que fa les comprovacions. `play` actualitza a l'arena els canvis que es van produint.

## Tests
Per acabar, s'han reallitzat tests unitaris pels mòduls `board.py` i `arena.py`. Els altres no tenen test perquè són prou senzills i es basen en el Board.

En els tests veureu que no hi ha test específics per **totes** les funcions, això és perquè, en alguns casos, provar que va bé una funció que inclou una altra funció implica que les dues han de funcionar com s'esperava. Aquest últim és el cas de `is_valid_move` (ja explicat anteriorment).

En el cas de l'arena, hi ha dues funcions de tests per van provant les diferents funcions implementades a la classe en dos grans grups: registrar-se/login/.../logout i game. He decidit fer-ho d'aquesta manera perquè l'arena té certa continuïtat i he pensat que tenia més sentit seguir aquesta estructura. No són proves aïllades sinó que tot plegat té una relació.

## Prova-ho tu mateix!!
Ara que ja coneixes el funcionament del projecte, et convido a provar-lo!
Només cal seguir les instruccions de la secció **Com jugar?** i podràs desafiar a un amic o posar a prova el bot.
Espero que gaudeixis jugant al Backgammon.