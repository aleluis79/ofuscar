import scrubadub, scrubadub_spacy
import re
from scrubadub.filth import Filth

class CBUFilth(Filth):
    type = "cbu"

class CreditCardFilth(Filth):
    type = "credit_card"

class DNIFilth(Filth):
    type = "dni"

class CBUDetector(scrubadub.detectors.RegexDetector):
    name = 'cbu_detector'
    filth_cls = CBUFilth
    regex = re.compile(r"\b\d{22}\b")

class CreditCardDetector(scrubadub.detectors.RegexDetector):
    name = 'creditCard_detector'
    filth_cls = CreditCardFilth
    regex = re.compile(r"\b(?:\d[ -]?){13,19}\b")

class DNIDetector(scrubadub.detectors.RegexDetector):
    name = 'dni_detector'
    filth_cls = DNIFilth
    regex = re.compile(r"\b\d{1,2}\.?\d{3}\.?\d{3}\b")


cleaner  = scrubadub.Scrubber(locale='es_AR')

cleaner.add_detector(scrubadub_spacy.detectors.SpacyEntityDetector(locale='en_US'))
cleaner.add_detector(CBUDetector)
cleaner.add_detector(CreditCardDetector)
cleaner.add_detector(DNIDetector)


text = """Mi número de teléfono es (221) 455-5555 y mi correo es pepe@argento.com. 
El cliente Juan Bautista Clavero tiene CBU 2850590940090418135201
Mi página web es https://www.argento.com y mi tarjeta de crédito es 1234 5678 9012 3456.
El director es Julio Altamira Fernadez es abogado y su DNI es 12.345.678.
Sin más dejo mi dirección 25 de Mayo 1234, La Plata, Buenos Aires.
"""

texto_new = cleaner.clean(text)

print(texto_new)