# AI-First | Zgredek | Wariant A · Pupilia

**Instrukcja dla autorki**  
Skopiuj odpowiedzi pod nagłówkami do odpowiadających im pól. Dołącz trzy wskazane archiwa. Ten dokument służy wyłącznie do przygotowania zgłoszenia. Pola współautorów są opcjonalne i dotyczą osób, które współtworzyły zgłaszaną pracę.

## Tytuł projektu

Zgredek – kiedy można zaprosić klienta po odbiór zamówienia? Analiza zmiany architektonicznej w Pupilii

## Wariant projektu

A – Skill

## 1. Dla kogo jest skill?

Dla architekta rozwiązań i analityka, którzy przed podjęciem decyzji projektowej muszą porównać oczekiwania biznesu z możliwościami istniejących systemów. Zgredek pomaga ustalić, które wnioski mają oparcie w źródłach, a które wymagają decyzji lub dodatkowego sprawdzenia.

## Jakie zadanie wykonuje? Podaj przykład scenariusza użycia

Przewoźnik zakończył transport, lecz sklep Pupilii przyjął tylko jedną z dwóch paczek. Czy można już wysłać klientowi wiadomość o gotowości do odbioru? Zgredek analizuje, co potwierdza każde źródło, kto może podjąć decyzję i jak obsłużyć wyjątek. Rozróżnia dostępność produktu, rezerwację koszyka, fizyczną gotowość zamówienia i uprawnienie do odbioru. Porównuje też odbiór z wydzielonej puli sklepu z dostawą z magazynu do sklepu.

## 2. Jakie dane wejściowe przyjmuje skill?

Skill dostaje opis zmiany i ponumerowane informacje źródłowe w Markdown. Przypadek D zawiera 12 opracowanych po angielsku ustaleń na podstawie studium przypadku Pupilia, wywiadów z pracownikami sklepu, dyrektorką sprzedaży i właścicielem technicznym platformy e-commerce oraz makiety ERP. Dołączyłam mapę źródeł i 14 dodatkowych pytań do analizy. Przypadki A–C pokazują wcześniejsze zastosowania skilla w raportowaniu i rozliczeniach.

**Przykładowe dane wejściowe** — `input.zip`

## 3. Jaki jest wynik działania skilla?

Wynikiem jest analiza z odniesieniami do źródeł, wariantami rozwiązania, ryzykami, propozycjami testów i pytaniami do właścicieli decyzji. W Pupilii Zgredek zalecił wstrzymanie powiadomienia, dopóki sklep nie potwierdzi gotowości całego uzgodnionego zamówienia. Rozpoznał też, że zakaz częściowej rezerwacji koszyka dotyczy innego etapu niż uzgodniona z klientem zmiana już opłaconego zamówienia. Wskazał ryzyko ponownego wydania towaru przy utracie łączności. Decyzja o wdrożeniu pozostaje po stronie człowieka.

**Przykładowe dane wyjściowe** — `output.zip`

## Jak testowałeś wynik skilla?

Po pierwszych próbach A–C doprecyzowano regułę przytaczania źródeł i poprawiono sekcje dowodowe. Wynik kontroli zapisanych analiz wzrósł z 23 do 26 na 26. W przypadku Pupilii asystent w ChatGPT zastosował tę samą wersję instrukcji do nowego materiału. W 14 pytaniach odpowiedzi i wymagane odniesienia do źródeł zgodziły się z wcześniej przygotowanym kluczem. Sprawdzono m.in. dane sprzed 60 i 61 sekund, brak paczki oraz utratę łączności przy wydaniu. Ten sam asystent przygotował kryteria i odpowiedzi, więc była to próba ze znanym kluczem. Skrypt porównał zapisane odpowiedzi i wykrył trzy celowe błędy w ich kopiach. Osobno sprawdzono zapis i odczyt sprawy w oryginalnym warsztacie Zgredka. Merytoryczna ocena uzasadnień pozostaje po stronie recenzenta.

## 4. Załącz skill

`skill.zip`

## 5. Czy skill wykorzystuje zewnętrzne narzędzia, łączy się np. do Jira przez MCP?

**Pozostaw pole niezaznaczone.** Skill pracuje na przekazanych materiałach. Lokalny warsztat i skrypty testowe służyły do osobnej weryfikacji. Skill nie wywołuje ich ani nie łączy się z systemami zewnętrznymi.

## Uwagi (opcjonalnie)

Projekt rozwija warsztat Zgredek z Forum Architektów IT 2026. Przy pomocy AI wyodrębniono samodzielny skill analyze-architecture, uporządkowano kontekst i sprawdzono wyniki. Główny przykład to przypadek D w plikach cases/D.md i results/D.md. Materiały są po angielsku. Pytania kontrolne i klucz powstały na potrzeby projektu. Analiza dotyczy projektu zmiany, bez wykonywania operacji w systemach Pupilii.

https://github.com/abober/ForumArchitektow2026
