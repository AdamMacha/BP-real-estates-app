#Inicializace knihovny
from .encryption import substitute_encrypt, substitute_decrypt
from .bigrams import get_bigrams, transition_matrix
from .plausibility import plausibility
from .mh import prolom_substitute